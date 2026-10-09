// StickyTodo -- small sticky-note todo lists that live on the Windows desktop.
//
// Owned by the self OS (BALLAST): os/self/os.json -> systems -> sticky-todo.
// Build + install: powershell -ExecutionPolicy Bypass -File os\self\sticky-todo\install.ps1
// Notes are plain markdown, one file per note, in %LOCALAPPDATA%\JARVIS\sticky-todo\notes\. They stay out of
// the repo on purpose: the auto-commit Stop hook would commit every checkbox. JARVIS does not read or track
// these lists (CLAUDE.md rule 8). They are Kenneth's task tool, not JARVIS state.
//
// Compiled by the .NET Framework csc that ships with Windows, so this is C# 5: no $"", no ?., no => members.
// ASCII only, because csc reads a BOM-less file in the system codepage.
//
// Controls
//   header : drag to move, double-click the title to rename, + new note, pin = always on top,
//            chevron = collapse to the title bar, x = delete note (its file moves to trash\)
//   tasks  : click the box to tick, double-click the text to edit, drag to reorder, hover x to delete
//   input  : Enter adds, pasting several lines adds one task per line, Esc clears
//   keys   : Up/Down scroll one task, PgUp/PgDn a page, Home/End to the top/bottom (Ctrl+Home/End while the
//            add box has text, since plain Home/End move its caret). While a task or the title is being edited,
//            every arrow moves the caret and nothing scrolls.
//            Ctrl+Z restores the last deleted task, Ctrl+N opens a new note
//   right-click anywhere for color, hide/clear completed, start with Windows, exit
using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Globalization;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;
using System.Windows.Forms;
using Microsoft.Win32;

namespace StickyTodo
{
    static class Program
    {
        [STAThread]
        static void Main(string[] args)
        {
            bool quit = args.Length > 0 && args[0] == "--quit";
            bool first;
            var mutex = new Mutex(true, @"Local\JARVIS-StickyTodo", out first);
            var showEvt = new EventWaitHandle(false, EventResetMode.AutoReset, @"Local\JARVIS-StickyTodo-Show");
            var quitEvt = new EventWaitHandle(false, EventResetMode.AutoReset, @"Local\JARVIS-StickyTodo-Quit");
            // One copy runs. Launching again raises the notes; --quit asks the running copy to save and exit.
            if (!first) { (quit ? quitEvt : showEvt).Set(); return; }
            if (quit) return;
            try { Native.SetProcessDPIAware(); } catch { }
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            Application.Run(new App(showEvt, quitEvt));
            GC.KeepAlive(mutex);
        }
    }

    static class Native
    {
        public static readonly IntPtr TopMost = new IntPtr(-1), NoTopMost = new IntPtr(-2);
        public const uint NoMoveSizeActivate = 0x13; // SWP_NOSIZE | SWP_NOMOVE | SWP_NOACTIVATE

        [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
        [DllImport("user32.dll")] public static extern bool ReleaseCapture();
        [DllImport("user32.dll")] public static extern IntPtr SendMessage(IntPtr hWnd, int msg, IntPtr wParam, IntPtr lParam);
        [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern IntPtr SendMessage(IntPtr hWnd, int msg, IntPtr wParam, string lParam);
        [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr hWnd, IntPtr after, int x, int y, int cx, int cy, uint flags);
        [DllImport("dwmapi.dll")] public static extern int DwmSetWindowAttribute(IntPtr hWnd, int attr, ref int value, int size);
    }

    sealed class Palette
    {
        public readonly string Name;
        public readonly Color Bg, Head, Field, Text, Muted, Line, Hover;

        Palette(string name, int bg, int head, int field, int text, int muted, bool dark)
        {
            Name = name; Bg = C(bg); Head = C(head); Field = C(field); Text = C(text); Muted = C(muted);
            Line = dark ? Color.FromArgb(70, 255, 255, 255) : Color.FromArgb(45, 0, 0, 0);
            Hover = dark ? Color.FromArgb(26, 255, 255, 255) : Color.FromArgb(18, 0, 0, 0);
        }

        static Color C(int rgb) { return Color.FromArgb(255, (rgb >> 16) & 255, (rgb >> 8) & 255, rgb & 255); }

        public static readonly Palette[] All = {
            new Palette("Yellow",   0xFFF2AB, 0xF7E38F, 0xFAEA9E, 0x2B2610, 0x86773A, false),
            new Palette("Green",    0xD4F5CC, 0xBDE9B1, 0xC8EFBE, 0x173019, 0x557A59, false),
            new Palette("Pink",     0xFFD6E7, 0xF8BED6, 0xFCCADF, 0x3A1424, 0x91566D, false),
            new Palette("Blue",     0xD3ECFF, 0xB9DDFA, 0xC6E5FD, 0x11283C, 0x4F7290, false),
            new Palette("Purple",   0xE6DBFF, 0xD4C5FB, 0xDDD0FD, 0x23173D, 0x6C5D95, false),
            new Palette("Charcoal", 0x2A2A2D, 0x202023, 0x36363A, 0xECECEC, 0x9A9AA2, true),
        };

        public static Palette Get(int i) { return All[i < 0 || i >= All.Length ? 0 : i]; }
    }

    sealed class Item { public string Text; public bool Done; }

    sealed class Note
    {
        public string Id, FilePath, Title = "To do";
        public List<Item> Items = new List<Item>();
        public int X = int.MinValue, Y, W, H, Tint;
        public bool OnTop = true, Min, HideDone;

        public int OpenCount { get { int n = 0; foreach (var it in Items) if (!it.Done) n++; return n; } }
        public int DoneCount { get { return Items.Count - OpenCount; } }
    }

    // One markdown file per note: a metadata comment, "# Title", then "- [ ] task" / "- [x] task" lines.
    static class Store
    {
        public static readonly string Root = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), @"JARVIS\sticky-todo");
        public static readonly string NotesDir = Path.Combine(Root, "notes");
        public static readonly string TrashDir = Path.Combine(Root, "trash");
        static readonly UTF8Encoding Utf8 = new UTF8Encoding(false);

        public static Note Create()
        {
            var n = new Note();
            n.Id = DateTime.Now.ToString("yyyyMMdd-HHmmss-fff", CultureInfo.InvariantCulture);
            n.FilePath = Path.Combine(NotesDir, n.Id + ".md");
            return n;
        }

        public static List<Note> LoadAll()
        {
            Directory.CreateDirectory(NotesDir);
            var list = new List<Note>();
            foreach (var f in Directory.GetFiles(NotesDir, "*.md"))
            {
                try { list.Add(Load(f)); } catch { }
            }
            list.Sort(delegate (Note a, Note b) { return string.CompareOrdinal(a.Id, b.Id); });
            return list;
        }

        static Note Load(string file)
        {
            var n = new Note();
            n.Id = Path.GetFileNameWithoutExtension(file);
            n.FilePath = file;
            foreach (var raw in File.ReadAllLines(file, Encoding.UTF8))
            {
                string line = raw.Trim();
                if (line.StartsWith("<!-- sticky-todo")) { ReadMeta(n, line); continue; }
                if (line.StartsWith("# ")) { n.Title = line.Substring(2).Trim(); continue; }
                if (!line.StartsWith("- ") && !line.StartsWith("* ")) continue;
                // Hand-edited files may use plain bullets; anything without a box is an open task.
                string body = line.Substring(2).Trim();
                bool done = false;
                if (body.StartsWith("[ ]")) body = body.Substring(3).Trim();
                else if (body.StartsWith("[x]") || body.StartsWith("[X]")) { body = body.Substring(3).Trim(); done = true; }
                if (body.Length > 0) n.Items.Add(new Item { Text = body, Done = done });
            }
            return n;
        }

        static void ReadMeta(Note n, string line)
        {
            foreach (var part in line.Split(' '))
            {
                int eq = part.IndexOf('=');
                int v;
                if (eq <= 0 || !int.TryParse(part.Substring(eq + 1), NumberStyles.Integer, CultureInfo.InvariantCulture, out v)) continue;
                switch (part.Substring(0, eq))
                {
                    case "x": n.X = v; break;
                    case "y": n.Y = v; break;
                    case "w": n.W = v; break;
                    case "h": n.H = v; break;
                    case "color": n.Tint = v; break;
                    case "top": n.OnTop = v != 0; break;
                    case "min": n.Min = v != 0; break;
                    case "hidedone": n.HideDone = v != 0; break;
                }
            }
        }

        public static void Save(Note n)
        {
            Directory.CreateDirectory(NotesDir);
            var sb = new StringBuilder();
            sb.AppendFormat(CultureInfo.InvariantCulture,
                "<!-- sticky-todo x={0} y={1} w={2} h={3} color={4} top={5} min={6} hidedone={7} -->\n",
                n.X, n.Y, n.W, n.H, n.Tint, n.OnTop ? 1 : 0, n.Min ? 1 : 0, n.HideDone ? 1 : 0);
            sb.Append("# ").Append(n.Title).Append('\n');
            foreach (var it in n.Items) sb.Append(it.Done ? "- [x] " : "- [ ] ").Append(it.Text).Append('\n');
            // Write a temp file and swap it in, so a crash mid-write can't truncate a list.
            string tmp = n.FilePath + ".tmp";
            File.WriteAllText(tmp, sb.ToString(), Utf8);
            if (!File.Exists(n.FilePath)) { File.Move(tmp, n.FilePath); return; }
            try { File.Replace(tmp, n.FilePath, null); }
            catch { File.Copy(tmp, n.FilePath, true); File.Delete(tmp); }
        }

        public static void Trash(Note n)
        {
            if (!File.Exists(n.FilePath)) return;
            Directory.CreateDirectory(TrashDir);
            string stamp = DateTime.Now.ToString("yyyyMMdd-HHmmss", CultureInfo.InvariantCulture);
            File.Move(n.FilePath, Path.Combine(TrashDir, n.Id + "-deleted-" + stamp + ".md"));
        }

        // Pasted lists arrive as "- [ ] x", "* x", "1. x"; keep only the task text.
        public static string CleanTask(string s)
        {
            s = (s ?? "").Replace('\t', ' ').Trim();
            string[] prefixes = { "- [ ] ", "- [x] ", "- [X] ", "- ", "* ", ((char)0x2022).ToString() + " " };
            foreach (var p in prefixes) if (s.StartsWith(p)) { s = s.Substring(p.Length).Trim(); break; }
            int i = 0;
            while (i < s.Length && i < 3 && char.IsDigit(s[i])) i++;
            if (i > 0 && i + 1 < s.Length && (s[i] == '.' || s[i] == ')') && s[i + 1] == ' ') s = s.Substring(i + 2).Trim();
            return s;
        }
    }

    sealed class App : ApplicationContext
    {
        public static App Current;
        public readonly float S; // DPI scale: 1.0 at 96 dpi

        const string RunKey = @"Software\Microsoft\Windows\CurrentVersion\Run";
        const string RunName = "JARVIS-StickyTodo";

        readonly List<NoteForm> forms = new List<NoteForm>();
        readonly HashSet<Note> dirty = new HashSet<Note>();
        readonly NotifyIcon tray;
        readonly System.Windows.Forms.Timer saveTimer;
        readonly Control marshal;
        bool quitting;

        public App(WaitHandle showEvt, WaitHandle quitEvt)
        {
            Current = this;
            marshal = new Control();
            if (marshal.Handle == IntPtr.Zero) throw new InvalidOperationException("no message window");
            using (var g = marshal.CreateGraphics()) S = g.DpiX / 96f;

            tray = new NotifyIcon();
            tray.Icon = MakeIcon();
            tray.Text = "Sticky Todo";
            tray.ContextMenuStrip = new ContextMenuStrip();
            tray.ContextMenuStrip.Opening += delegate (object s, CancelEventArgs e) { BuildTrayMenu(tray.ContextMenuStrip); e.Cancel = false; };
            tray.MouseClick += delegate (object s, MouseEventArgs e) { if (e.Button == MouseButtons.Left) ShowAll(); };
            tray.Visible = true;

            // Changes are batched and written 400 ms later, so a drag doesn't write a file per pixel.
            saveTimer = new System.Windows.Forms.Timer();
            saveTimer.Interval = 400;
            saveTimer.Tick += delegate { Flush(); };
            saveTimer.Start();

            ThreadPool.RegisterWaitForSingleObject(showEvt, delegate { Post(ShowAll); }, null, -1, false);
            ThreadPool.RegisterWaitForSingleObject(quitEvt, delegate { Post(Quit); }, null, -1, false);
            SystemEvents.SessionEnding += delegate { Flush(); };

            bool firstRun = !Directory.Exists(Store.NotesDir);
            var notes = Store.LoadAll();
            if (notes.Count == 0)
            {
                var n = NewModel(null);
                if (firstRun)
                {
                    n.Items.Add(new Item { Text = "Tick the box when it's done", Done = true });
                    n.Items.Add(new Item { Text = "Double-click a task to edit it" });
                    n.Items.Add(new Item { Text = "Drag a task to move it" });
                    n.Items.Add(new Item { Text = "Right-click for colors and options" });
                }
                MarkDirty(n);
                notes.Add(n);
            }
            foreach (var n in notes) Open(n);
            UpdateTray();
        }

        void Post(MethodInvoker m) { try { marshal.BeginInvoke(m); } catch { } }

        public Note NewModel(NoteForm near)
        {
            var n = Store.Create();
            n.W = (int)(210 * S);
            n.H = (int)(230 * S);
            if (near != null)
            {
                n.X = near.Left + (int)(26 * S);
                n.Y = near.Top + (int)(26 * S);
                n.Tint = (near.Model.Tint + 1) % (Palette.All.Length - 1); // cycle the light colors
                n.OnTop = near.Model.OnTop;
            }
            else
            {
                var wa = Screen.PrimaryScreen.WorkingArea;
                n.X = wa.Right - n.W - (int)(16 * S);
                n.Y = wa.Bottom - n.H - (int)(16 * S);
            }
            return n;
        }

        NoteForm Open(Note n)
        {
            var f = new NoteForm(n);
            forms.Add(f);
            f.FormClosed += delegate
            {
                forms.Remove(f);
                if (!f.Deleted) Flush();
                if (forms.Count == 0 && !quitting) Quit();
            };
            f.Show();
            return f;
        }

        public void NewNote(NoteForm near)
        {
            var n = NewModel(near);
            MarkDirty(n);
            var f = Open(n);
            f.Activate();
            f.FocusInput();
        }

        public void Delete(NoteForm f)
        {
            int open = f.Model.OpenCount;
            if (open > 0)
            {
                string msg = "Delete \"" + f.Model.Title + "\" and its " + open + " open task" + (open == 1 ? "" : "s") + "?\n\n"
                           + "The file moves to the trash folder, so it can be recovered.";
                if (MessageBox.Show(f, msg, "Sticky Todo", MessageBoxButtons.YesNo, MessageBoxIcon.Warning, MessageBoxDefaultButton.Button2) != DialogResult.Yes) return;
            }
            dirty.Remove(f.Model);
            try { Store.Trash(f.Model); } catch { }
            f.Deleted = true;
            if (forms.Count == 1) NewNote(null); // there is always one note on the desktop; Exit is in the menu
            f.Close();
        }

        public void ShowAll()
        {
            // Reopen any note that was closed with Alt+F4, then raise them all.
            var open = new HashSet<string>();
            foreach (var f in forms) open.Add(f.Model.Id);
            foreach (var n in Store.LoadAll()) if (!open.Contains(n.Id)) Open(n);
            NoteForm last = null;
            foreach (var f in forms) { f.Raise(); last = f; }
            if (last != null) last.Activate();
        }

        public void MarkDirty(Note n) { dirty.Add(n); }

        public void Flush()
        {
            if (dirty.Count > 0)
            {
                var batch = new List<Note>(dirty);
                dirty.Clear();
                foreach (var n in batch)
                {
                    try { Store.Save(n); } catch { dirty.Add(n); }
                }
            }
            UpdateTray();
        }

        void UpdateTray()
        {
            if (quitting) return;
            int open = 0;
            foreach (var f in forms) open += f.Model.OpenCount;
            string t = "Sticky Todo - " + open + " open";
            try { if (tray.Text != t) tray.Text = t; } catch { }
        }

        public void Quit()
        {
            if (quitting) return;
            Flush();
            quitting = true;
            saveTimer.Stop();
            foreach (var f in forms.ToArray()) f.Close();
            if (dirty.Count > 0) foreach (var n in new List<Note>(dirty)) { try { Store.Save(n); } catch { } }
            tray.Visible = false;
            tray.Dispose();
            ExitThread();
        }

        public static bool AutoStart
        {
            get { using (var k = Registry.CurrentUser.OpenSubKey(RunKey)) return k != null && k.GetValue(RunName) != null; }
            set
            {
                using (var k = Registry.CurrentUser.CreateSubKey(RunKey))
                {
                    if (value) k.SetValue(RunName, "\"" + Application.ExecutablePath + "\"");
                    else k.DeleteValue(RunName, false);
                }
            }
        }

        void BuildTrayMenu(ContextMenuStrip m)
        {
            m.Items.Clear();
            m.Items.Add("Show all notes", null, delegate { ShowAll(); });
            m.Items.Add("New note", null, delegate { NewNote(forms.Count > 0 ? forms[forms.Count - 1] : null); });
            m.Items.Add(new ToolStripSeparator());
            AddCommon(m.Items);
        }

        public void AddCommon(ToolStripItemCollection items)
        {
            var auto = new ToolStripMenuItem("Start with Windows");
            auto.Checked = AutoStart;
            auto.Click += delegate { try { AutoStart = !AutoStart; } catch { } };
            items.Add(auto);
            items.Add("Open notes folder", null, delegate { Process.Start("explorer.exe", "\"" + Store.NotesDir + "\""); });
            items.Add(new ToolStripSeparator());
            items.Add("Exit", null, delegate { Quit(); });
        }

        static Icon MakeIcon()
        {
            int s = SystemInformation.SmallIconSize.Width;
            using (var bmp = new Bitmap(s, s))
            {
                using (var g = Graphics.FromImage(bmp))
                {
                    g.SmoothingMode = SmoothingMode.AntiAlias;
                    g.Clear(Color.Transparent);
                    using (var path = NoteForm.Round(new RectangleF(1, 1, s - 2, s - 2), s / 6f))
                    using (var b = new SolidBrush(Color.FromArgb(255, 224, 102))) g.FillPath(b, path);
                    using (var pen = new Pen(Color.FromArgb(110, 90, 20), Math.Max(1f, s / 14f)))
                        for (int i = 0; i < 3; i++)
                        {
                            float y = s * (0.34f + 0.2f * i);
                            g.DrawLine(pen, s * 0.26f, y, s * (i == 2 ? 0.56f : 0.74f), y);
                        }
                }
                return Icon.FromHandle(bmp.GetHicon());
            }
        }
    }

    sealed class NoteForm : Form
    {
        public readonly Note Model;
        public readonly Font TitleFont, ItemFont, StrikeFont, IconFont;
        public readonly bool Mdl2;
        public bool Deleted;

        readonly ListPanel list;
        readonly TextBox input;
        readonly ContextMenuStrip menu;
        readonly ToolTip tip = new ToolTip();
        readonly int HH, G; // header height, resize-edge width
        readonly Rectangle[] btn = new Rectangle[4]; // new, pin, collapse, delete
        int hotBtn = -1, pressBtn = -1;
        Point pressPt;
        bool headPressed, ready;
        TextBox titleEdit;
        Item lastDeleted;
        int lastDeletedAt;
        static Bitmap[] swatches;

        public NoteForm(Note n)
        {
            Model = n;
            float S = App.Current.S;
            HH = (int)(26 * S);
            G = (int)(6 * S);
            TitleFont = new Font("Segoe UI Semibold", 9f);
            ItemFont = new Font("Segoe UI", 9f);
            StrikeFont = new Font(ItemFont, FontStyle.Strikeout);
            IconFont = new Font("Segoe MDL2 Assets", 7.5f);
            Mdl2 = IconFont.Name == "Segoe MDL2 Assets";

            FormBorderStyle = FormBorderStyle.None;
            ShowInTaskbar = false;
            StartPosition = FormStartPosition.Manual;
            MaximizeBox = false;
            Text = "Sticky Todo";
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.ResizeRedraw | ControlStyles.UserPaint, true);

            list = new ListPanel(this);
            input = new TextBox();
            input.BorderStyle = BorderStyle.None;
            input.Font = ItemFont;
            input.KeyDown += InputKeyDown;
            input.HandleCreated += delegate { Native.SendMessage(input.Handle, 0x1501 /* EM_SETCUEBANNER */, (IntPtr)1, "Add a task"); };
            Controls.Add(list);
            Controls.Add(input);

            menu = new ContextMenuStrip();
            menu.Opening += delegate (object s, CancelEventArgs e) { BuildMenu(); e.Cancel = false; };
            ContextMenuStrip = menu;
            list.ContextMenuStrip = menu;

            ApplyMinSize();
            Bounds = Fit(n);
            ApplyColors();
            ready = true;
        }

        public Palette Pal { get { return Palette.Get(Model.Tint); } }

        protected override CreateParams CreateParams
        {
            get
            {
                var cp = base.CreateParams;
                cp.ClassStyle |= 0x20000;                    // CS_DROPSHADOW
                cp.ExStyle |= 0x80;                          // WS_EX_TOOLWINDOW: no taskbar or Alt+Tab entry
                if (Model != null && Model.OnTop) cp.ExStyle |= 0x8; // WS_EX_TOPMOST, set here because Form.TopMost steals focus
                return cp;
            }
        }

        protected override bool ShowWithoutActivation { get { return true; } }

        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            try { int round = 3; Native.DwmSetWindowAttribute(Handle, 33, ref round, 4); } catch { } // Win11 small rounded corners
        }

        Rectangle Fit(Note n)
        {
            float S = App.Current.S;
            n.W = n.W <= 0 ? (int)(210 * S) : Math.Max(n.W, (int)(150 * S));
            n.H = n.H <= 0 ? (int)(230 * S) : Math.Max(n.H, (int)(100 * S));
            var r = new Rectangle(n.X, n.Y, n.W, n.Min ? HH : n.H);
            // A note saved on a monitor that is gone comes back to the primary screen.
            bool onScreen = false;
            foreach (var sc in Screen.AllScreens)
            {
                var hit = Rectangle.Intersect(sc.WorkingArea, new Rectangle(r.X, r.Y, r.Width, HH));
                if (hit.Width >= 40 * S && hit.Height >= HH / 2) onScreen = true;
            }
            if (!onScreen)
            {
                var wa = Screen.PrimaryScreen.WorkingArea;
                r.X = n.X = wa.Right - n.W - (int)(16 * S);
                r.Y = n.Y = wa.Bottom - n.H - (int)(16 * S);
            }
            return r;
        }

        void ApplyColors()
        {
            var p = Pal;
            BackColor = p.Bg;
            list.BackColor = p.Bg;
            input.BackColor = p.Field;
            input.ForeColor = p.Text;
            Invalidate(true);
        }

        void ApplyMinSize()
        {
            float S = App.Current.S;
            MinimumSize = new Size((int)(150 * S), Model.Min ? HH : (int)(100 * S));
        }

        public void Changed()
        {
            list.Reflow();
            Invalidate(new Rectangle(0, 0, ClientSize.Width, HH));
            App.Current.MarkDirty(Model);
        }

        public void FocusInput()
        {
            if (!Model.Min && input.CanFocus) input.Focus();
        }

        public void Raise()
        {
            if (!Visible) Show();
            Native.SetWindowPos(Handle, Native.TopMost, 0, 0, 0, 0, Native.NoMoveSizeActivate);
            if (!Model.OnTop) Native.SetWindowPos(Handle, Native.NoTopMost, 0, 0, 0, 0, Native.NoMoveSizeActivate);
        }

        public void RemoveItem(int index)
        {
            lastDeleted = Model.Items[index];
            lastDeletedAt = index;
            Model.Items.RemoveAt(index);
            Changed();
        }

        void SetTop(bool v)
        {
            Model.OnTop = v;
            Native.SetWindowPos(Handle, v ? Native.TopMost : Native.NoTopMost, 0, 0, 0, 0, Native.NoMoveSizeActivate);
            Changed();
        }

        void SetMin(bool v)
        {
            if (v == Model.Min) return;
            list.EndEdit(true);
            EndRename(true);
            Model.Min = v;
            if (v) { ApplyMinSize(); Height = HH; }
            else { Height = Model.H; ApplyMinSize(); }
            PerformLayout();
            Invalidate();
            Changed();
        }

        // ---- layout + paint -------------------------------------------------------------------------

        protected override void OnLayout(LayoutEventArgs e)
        {
            base.OnLayout(e);
            if (list == null) return;
            float S = App.Current.S;
            int w = ClientSize.Width, h = ClientSize.Height;
            int bw = (int)(22 * S), x = w - (int)(3 * S);
            for (int i = btn.Length - 1; i >= 0; i--) { x -= bw; btn[i] = new Rectangle(x, 0, bw, HH); }
            list.Visible = input.Visible = !Model.Min;
            if (Model.Min) return;
            int ih = input.PreferredHeight;
            int iy = h - ih - (int)(9 * S);
            input.Bounds = new Rectangle((int)(14 * S), iy, Math.Max(10, w - (int)(36 * S)), ih);
            list.Bounds = new Rectangle((int)(4 * S), HH + (int)(3 * S), w - (int)(8 * S), Math.Max(0, iy - HH - (int)(12 * S)));
        }

        Rectangle FieldRect()
        {
            float S = App.Current.S;
            int x = (int)(8 * S);
            return new Rectangle(x, input.Top - (int)(4 * S), input.Right + (int)(6 * S) - x, input.Height + (int)(8 * S));
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            var p = Pal;
            float S = App.Current.S;
            int w = ClientSize.Width, h = ClientSize.Height;
            using (var b = new SolidBrush(p.Head)) g.FillRectangle(b, 0, 0, w, HH);
            g.SmoothingMode = SmoothingMode.AntiAlias;

            const TextFormatFlags one = TextFormatFlags.SingleLine | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPrefix | TextFormatFlags.NoPadding;
            if (titleEdit == null)
            {
                int open = Model.OpenCount;
                string count = open > 0 ? open.ToString(CultureInfo.InvariantCulture) : (Model.Items.Count > 0 ? "all done" : "");
                int tx = (int)(10 * S), right = btn[0].Left - (int)(2 * S);
                int cw = count.Length > 0 ? TextRenderer.MeasureText(g, count, ItemFont, Size.Empty, one).Width + (int)(6 * S) : 0;
                int tw = Math.Min(TextRenderer.MeasureText(g, Model.Title, TitleFont, Size.Empty, one).Width, Math.Max(0, right - tx - cw));
                TextRenderer.DrawText(g, Model.Title, TitleFont, new Rectangle(tx, 0, tw, HH), p.Text, one | TextFormatFlags.EndEllipsis);
                if (cw > 0) TextRenderer.DrawText(g, count, ItemFont, new Rectangle(tx + tw + (int)(6 * S), 0, cw, HH), p.Muted, one);
            }

            for (int i = 0; i < btn.Length; i++)
            {
                if (i == hotBtn)
                    using (var b = new SolidBrush(p.Hover))
                    using (var path = Round(Rectangle.Inflate(btn[i], -(int)(2 * S), -(int)(4 * S)), 3 * S)) g.FillPath(b, path);
                bool lit = i == hotBtn || (i == 1 && Model.OnTop);
                TextRenderer.DrawText(g, Glyph(i), IconFont, btn[i], lit ? p.Text : p.Muted,
                    TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine);
            }

            if (!Model.Min)
            {
                using (var b = new SolidBrush(p.Field))
                using (var path = Round(FieldRect(), 5 * S)) g.FillPath(b, path);
                // resize grip: a small triangle of dots in the corner
                float d = 2f * S, step = 4f * S;
                using (var b = new SolidBrush(p.Muted))
                    for (int r = 0; r < 3; r++)
                        for (int c = 0; c < 3 - r; c++)
                            g.FillEllipse(b, w - 5 * S - c * step - d / 2, h - 5 * S - r * step - d / 2, d, d);
            }

            g.SmoothingMode = SmoothingMode.None;
            using (var pen = new Pen(p.Line)) g.DrawRectangle(pen, 0, 0, w - 1, h - 1);
        }

        string Glyph(int i)
        {
            if (!Mdl2) return i == 0 ? "+" : i == 1 ? (Model.OnTop ? "*" : "o") : i == 2 ? (Model.Min ? "v" : "^") : "x";
            switch (i)
            {
                case 0: return ((char)0xE710).ToString();                           // Add
                case 1: return Model.OnTop ? ((char)0xE842).ToString() : ((char)0xE718).ToString();  // PinnedFill / Pin
                case 2: return Model.Min ? ((char)0xE70D).ToString() : ((char)0xE70E).ToString();    // ChevronDown / ChevronUp
                default: return ((char)0xE711).ToString();                          // Cancel
            }
        }

        string Tip(int i)
        {
            if (i == 0) return "New note";
            if (i == 1) return Model.OnTop ? "Stop keeping on top" : "Keep on top";
            if (i == 2) return Model.Min ? "Expand" : "Collapse";
            return "Delete note";
        }

        public static GraphicsPath Round(RectangleF r, float rad)
        {
            var path = new GraphicsPath();
            float d = Math.Max(1f, Math.Min(rad * 2, Math.Min(r.Width, r.Height)));
            path.AddArc(r.X, r.Y, d, d, 180, 90);
            path.AddArc(r.Right - d, r.Y, d, d, 270, 90);
            path.AddArc(r.Right - d, r.Bottom - d, d, d, 0, 90);
            path.AddArc(r.X, r.Bottom - d, d, d, 90, 90);
            path.CloseFigure();
            return path;
        }

        // ---- header mouse: buttons, drag, rename ----------------------------------------------------

        int HitBtn(Point pt)
        {
            for (int i = 0; i < btn.Length; i++) if (btn[i].Contains(pt)) return i;
            return -1;
        }

        void SetHot(int i)
        {
            if (i == hotBtn) return;
            hotBtn = i;
            Cursor = i >= 0 ? Cursors.Hand : Cursors.Default;
            Invalidate(new Rectangle(0, 0, ClientSize.Width, HH));
            if (i >= 0) tip.Show(Tip(i), this, btn[i].Left, HH + 2, 1500);
            else tip.Hide(this);
        }

        protected override void OnMouseMove(MouseEventArgs e)
        {
            base.OnMouseMove(e);
            if (headPressed && e.Button == MouseButtons.Left)
            {
                var ds = SystemInformation.DragSize;
                if (Math.Abs(e.X - pressPt.X) > ds.Width || Math.Abs(e.Y - pressPt.Y) > ds.Height)
                {
                    // Hand the drag to Windows (WM_NCLBUTTONDOWN on HTCAPTION): native, smooth, snaps like a window.
                    headPressed = false;
                    Native.ReleaseCapture();
                    Native.SendMessage(Handle, 0xA1, (IntPtr)2, IntPtr.Zero);
                }
                return;
            }
            SetHot(e.Y < HH ? HitBtn(e.Location) : -1);
        }

        protected override void OnMouseLeave(EventArgs e)
        {
            base.OnMouseLeave(e);
            SetHot(-1);
        }

        protected override void OnMouseDown(MouseEventArgs e)
        {
            base.OnMouseDown(e);
            if (e.Button != MouseButtons.Left || e.Y >= HH) return;
            pressBtn = HitBtn(e.Location);
            if (pressBtn >= 0) return;
            if (e.Clicks == 2) { headPressed = false; BeginRename(); return; }
            headPressed = true;
            pressPt = e.Location;
        }

        protected override void OnMouseUp(MouseEventArgs e)
        {
            base.OnMouseUp(e);
            headPressed = false;
            int b = pressBtn;
            pressBtn = -1;
            if (e.Button != MouseButtons.Left || b < 0 || HitBtn(e.Location) != b) return;
            if (b == 0) App.Current.NewNote(this);
            else if (b == 1) SetTop(!Model.OnTop);
            else if (b == 2) SetMin(!Model.Min);
            else App.Current.Delete(this);
        }

        protected override void WndProc(ref Message m)
        {
            base.WndProc(ref m);
            // WM_NCHITTEST in the client area: turn the outer few pixels into resize edges.
            if (m.Msg != 0x84 || m.Result.ToInt64() != 1) return;
            long lp = m.LParam.ToInt64();
            var pt = PointToClient(new Point((short)(lp & 0xFFFF), (short)((lp >> 16) & 0xFFFF)));
            int w = ClientSize.Width, h = ClientSize.Height;
            bool l = pt.X < G, r = pt.X >= w - G, top = pt.Y < Math.Max(2, G / 2), bot = pt.Y >= h - G;
            int hit = 0;
            if (Model.Min) hit = l ? 10 : r ? 11 : 0;                       // collapsed: width only
            else if (pt.X >= w - 2 * G && pt.Y >= h - 2 * G) hit = 17;      // the grip
            else if (top && l) hit = 13;
            else if (top && r) hit = 14;
            else if (bot && l) hit = 16;
            else if (bot && r) hit = 17;
            else if (l) hit = 10;
            else if (r) hit = 11;
            else if (top) hit = 12;
            else if (bot) hit = 15;
            if (hit != 0) m.Result = (IntPtr)hit;
        }

        protected override void OnLocationChanged(EventArgs e)
        {
            base.OnLocationChanged(e);
            if (!ready) return;
            Model.X = Left;
            Model.Y = Top;
            App.Current.MarkDirty(Model);
        }

        protected override void OnSizeChanged(EventArgs e)
        {
            base.OnSizeChanged(e);
            if (!ready) return;
            Model.W = Width;
            if (!Model.Min) Model.H = Height;
            App.Current.MarkDirty(Model);
        }

        protected override void OnActivated(EventArgs e)
        {
            base.OnActivated(e);
            if (titleEdit == null && !list.Editing) FocusInput();
        }

        protected override void OnFormClosing(FormClosingEventArgs e)
        {
            list.EndEdit(true);
            EndRename(true);
            base.OnFormClosing(e);
        }

        void Later(MethodInvoker m)
        {
            if (IsHandleCreated && !IsDisposed) BeginInvoke(m);
        }

        void BeginRename()
        {
            if (titleEdit != null) return;
            float S = App.Current.S;
            var ed = new TextBox();
            ed.BorderStyle = BorderStyle.None;
            ed.Font = TitleFont;
            ed.BackColor = Pal.Field;
            ed.ForeColor = Pal.Text;
            ed.Text = Model.Title;
            int th = ed.PreferredHeight;
            ed.Bounds = new Rectangle((int)(10 * S), (HH - th) / 2, Math.Max(20, btn[0].Left - (int)(14 * S)), th);
            ed.KeyDown += delegate (object s, KeyEventArgs e)
            {
                if (e.KeyCode != Keys.Enter && e.KeyCode != Keys.Escape) return;
                e.SuppressKeyPress = true;
                bool commit = e.KeyCode == Keys.Enter;
                Later(delegate { if (titleEdit == ed) EndRename(commit); });
            };
            ed.LostFocus += delegate { Later(delegate { if (titleEdit == ed) EndRename(true); }); };
            titleEdit = ed;
            Controls.Add(ed);
            ed.BringToFront();
            Activate();
            ed.Focus();
            ed.SelectAll();
            Invalidate(new Rectangle(0, 0, ClientSize.Width, HH));
        }

        void EndRename(bool commit)
        {
            if (titleEdit == null) return;
            var ed = titleEdit;
            titleEdit = null;
            string t = ed.Text.Trim();
            if (commit && t.Length > 0) Model.Title = t;
            Controls.Remove(ed);
            ed.Dispose();
            Changed();
            FocusInput();
        }

        // ---- input + keys ---------------------------------------------------------------------------

        void InputKeyDown(object sender, KeyEventArgs e)
        {
            if (e.KeyCode == Keys.Enter) { e.SuppressKeyPress = true; Add(input.Text); input.Clear(); }
            else if (e.KeyCode == Keys.Escape) { e.SuppressKeyPress = true; input.Clear(); }
            else if (e.Control && e.KeyCode == Keys.V && Clipboard.ContainsText())
            {
                // A single-line box keeps only the first pasted line, so multi-line pastes become one task per line.
                string t = Clipboard.GetText();
                if (t.IndexOf('\n') >= 0) { e.SuppressKeyPress = true; Add(input.Text + t); input.Clear(); }
            }
        }

        void Add(string text)
        {
            int added = 0;
            foreach (var line in text.Replace("\r", "").Split('\n'))
            {
                string t = Store.CleanTask(line);
                if (t.Length == 0) continue;
                Model.Items.Add(new Item { Text = t });
                added++;
            }
            if (added == 0) return;
            Changed();
            list.ScrollToEnd();
        }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == (Keys.Control | Keys.N)) { App.Current.NewNote(this); return true; }
            if (keyData == (Keys.Control | Keys.Z) && lastDeleted != null && !list.Editing && titleEdit == null && input.TextLength == 0)
            {
                Model.Items.Insert(Math.Min(lastDeletedAt, Model.Items.Count), lastDeleted);
                lastDeleted = null;
                Changed();
                return true;
            }
            if (IsScrollKey(keyData) && list.ScrollKey(keyData & Keys.KeyCode)) return true;
            return base.ProcessCmdKey(ref msg, keyData);
        }

        // Keys that scroll the list. The add box is one line, so Up/Down/PgUp/PgDn have no caret job there and
        // scroll instead. Home/End stay with its caret once something is typed; Ctrl+Home/End always scroll.
        // The task editor and the title box keep every key: no scrolling while editing text in place.
        bool IsScrollKey(Keys keyData)
        {
            if (Model.Min || titleEdit != null || list.Editing) return false;
            Keys k = keyData & Keys.KeyCode, mods = keyData & Keys.Modifiers;
            if (mods == Keys.None && (k == Keys.Up || k == Keys.Down || k == Keys.PageUp || k == Keys.PageDown)) return true;
            if (k != Keys.Home && k != Keys.End) return false;
            return mods == Keys.Control || (mods == Keys.None && input.TextLength == 0);
        }

        // ---- context menu ---------------------------------------------------------------------------

        void BuildMenu()
        {
            list.EndEdit(true);
            EndRename(true);
            menu.Items.Clear();
            menu.Items.Add("Rename", null, delegate { BeginRename(); });
            var colors = new ToolStripMenuItem("Color");
            for (int i = 0; i < Palette.All.Length; i++)
            {
                int c = i;
                var it = new ToolStripMenuItem(Palette.All[i].Name, Swatch(i), delegate { Model.Tint = c; ApplyColors(); Changed(); });
                it.Checked = Model.Tint == i;
                colors.DropDownItems.Add(it);
            }
            menu.Items.Add(colors);
            AddCheck("Always on top", Model.OnTop, delegate { SetTop(!Model.OnTop); });
            AddCheck("Hide completed", Model.HideDone, delegate { Model.HideDone = !Model.HideDone; Changed(); });
            int done = Model.DoneCount;
            var clear = menu.Items.Add("Clear completed" + (done > 0 ? " (" + done + ")" : ""), null,
                delegate { Model.Items.RemoveAll(x => x.Done); Changed(); });
            clear.Enabled = done > 0;
            menu.Items.Add(new ToolStripSeparator());
            menu.Items.Add("New note", null, delegate { App.Current.NewNote(this); });
            menu.Items.Add("Delete note", null, delegate { App.Current.Delete(this); });
            menu.Items.Add(new ToolStripSeparator());
            App.Current.AddCommon(menu.Items);
        }

        void AddCheck(string text, bool on, EventHandler click)
        {
            var it = new ToolStripMenuItem(text, null, click);
            it.Checked = on;
            menu.Items.Add(it);
        }

        static Image Swatch(int i)
        {
            if (swatches == null)
            {
                swatches = new Bitmap[Palette.All.Length];
                for (int k = 0; k < swatches.Length; k++)
                {
                    var bmp = new Bitmap(12, 12);
                    using (var g = Graphics.FromImage(bmp))
                    {
                        g.Clear(Palette.All[k].Bg);
                        using (var pen = new Pen(Color.FromArgb(90, 0, 0, 0))) g.DrawRectangle(pen, 0, 0, 11, 11);
                    }
                    swatches[k] = bmp;
                }
            }
            return swatches[i];
        }
    }

    // The task list: owner-drawn rows, so a note with 40 tasks is still one window handle, not 80 controls.
    sealed class ListPanel : Control
    {
        struct Row { public int Item, Top, Height; }

        const TextFormatFlags Flags = TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix | TextFormatFlags.TextBoxControl | TextFormatFlags.NoPadding;

        readonly NoteForm f;
        readonly List<Row> rows = new List<Row>();
        readonly int padL, box, textX, delW, vpad;
        int contentH, scroll, lineH, hover = -1, press = -1, dropSlot = -1, editItem = -1;
        bool hoverX, dragging;
        Point pressPt;
        TextBox editor;

        public ListPanel(NoteForm owner)
        {
            f = owner;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw, true);
            float S = App.Current.S;
            padL = (int)(6 * S);
            box = (int)(13 * S);
            textX = padL + box + (int)(8 * S);
            delW = (int)(20 * S);
            vpad = (int)(3 * S);
        }

        public bool Editing { get { return editor != null; } }
        List<Item> Items { get { return f.Model.Items; } }

        public void Reflow()
        {
            rows.Clear();
            lineH = TextRenderer.MeasureText("Ag", f.ItemFont, Size.Empty, TextFormatFlags.NoPadding).Height;
            int tw = Math.Max(20, Width - textX - delW);
            int y = 0;
            for (int i = 0; i < Items.Count; i++)
            {
                if (Items[i].Done && f.Model.HideDone) continue;
                int th = TextRenderer.MeasureText(Items[i].Text, f.ItemFont, new Size(tw, int.MaxValue), Flags).Height;
                var r = new Row();
                r.Item = i;
                r.Top = y;
                r.Height = Math.Max(th, lineH) + 2 * vpad;
                rows.Add(r);
                y += r.Height;
            }
            contentH = y;
            Clamp();
            Invalidate();
        }

        void Clamp() { scroll = Math.Max(0, Math.Min(scroll, contentH - Height)); }

        public void ScrollToEnd() { scroll = contentH; Clamp(); Invalidate(); }

        // Scroll to y (clamped). The row under a resting mouse changes, so hover and its delete x follow it.
        void ScrollTo(int y)
        {
            int old = scroll;
            scroll = y;
            Clamp();
            if (scroll == old) return;
            var pt = PointToClient(MousePosition);
            hover = ClientRectangle.Contains(pt) ? RowAt(pt.Y) : -1;
            hoverX = hover >= 0 && OnDelete(pt.X);
            Invalidate();
        }

        // Keyboard scrolling. Up/Down move one task, whatever its wrapped height, so a long task is one press,
        // not three. A task taller than the view moves a page at a time instead of jumping past its middle.
        public bool ScrollKey(Keys k)
        {
            if (editor != null || dragging || rows.Count == 0) return false;
            int page = Math.Max(lineH, Height - lineH - 2 * vpad); // a page keeps one row of overlap
            switch (k)
            {
                case Keys.Down:
                    foreach (var r in rows) if (r.Top > scroll) { ScrollTo(Math.Min(r.Top, scroll + page)); return true; }
                    ScrollTo(contentH);
                    return true;
                case Keys.Up:
                    for (int i = rows.Count - 1; i >= 0; i--) if (rows[i].Top < scroll) { ScrollTo(Math.Max(rows[i].Top, scroll - page)); return true; }
                    ScrollTo(0);
                    return true;
                case Keys.PageDown: ScrollTo(scroll + page); return true;
                case Keys.PageUp: ScrollTo(scroll - page); return true;
                case Keys.Home: ScrollTo(0); return true;
                case Keys.End: ScrollTo(contentH); return true;
            }
            return false;
        }

        protected override void OnSizeChanged(EventArgs e)
        {
            base.OnSizeChanged(e);
            Reflow();
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            var p = f.Pal;
            float S = App.Current.S;
            g.Clear(p.Bg);
            if (rows.Count == 0)
            {
                string msg = Items.Count == 0 ? "Nothing yet. Add a task below." : "All done. " + Items.Count + " hidden.";
                TextRenderer.DrawText(g, msg, f.ItemFont, new Rectangle(padL, 0, Width - 2 * padL, Math.Min(Height, (int)(48 * S))), p.Muted,
                    TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix);
                return;
            }
            g.SmoothingMode = SmoothingMode.AntiAlias;
            for (int k = 0; k < rows.Count; k++)
            {
                var row = rows[k];
                int top = row.Top - scroll;
                if (top + row.Height < 0 || top > Height) continue;
                var it = Items[row.Item];
                bool hot = k == hover && !dragging && editor == null;
                if (hot || (dragging && k == press))
                    using (var b = new SolidBrush(p.Hover))
                    using (var path = NoteForm.Round(new Rectangle(0, top, Width, row.Height), 4 * S)) g.FillPath(b, path);

                var cb = new RectangleF(padL, top + vpad + (lineH - box) / 2f, box, box);
                using (var path = NoteForm.Round(cb, 3 * S))
                {
                    if (it.Done)
                    {
                        using (var b = new SolidBrush(p.Muted)) g.FillPath(b, path);
                        using (var pen = new Pen(p.Bg, 1.7f * S))
                        {
                            pen.StartCap = pen.EndCap = LineCap.Round;
                            pen.LineJoin = LineJoin.Round;
                            g.DrawLines(pen, new[] {
                                new PointF(cb.X + cb.Width * 0.24f, cb.Y + cb.Height * 0.52f),
                                new PointF(cb.X + cb.Width * 0.43f, cb.Y + cb.Height * 0.71f),
                                new PointF(cb.X + cb.Width * 0.77f, cb.Y + cb.Height * 0.31f) });
                        }
                    }
                    else using (var pen = new Pen(p.Muted, 1.2f * S)) g.DrawPath(pen, path);
                }

                if (row.Item != editItem)
                    TextRenderer.DrawText(g, it.Text, it.Done ? f.StrikeFont : f.ItemFont,
                        new Rectangle(textX, top + vpad, Width - textX - delW, row.Height - 2 * vpad), it.Done ? p.Muted : p.Text, Flags);
                if (hot)
                    TextRenderer.DrawText(g, f.Mdl2 ? ((char)0xE711).ToString() : "x", f.IconFont, new Rectangle(Width - delW, top, delW, lineH + 2 * vpad),
                        hoverX ? p.Text : p.Muted, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine);
            }

            if (dragging && dropSlot >= 0)
            {
                int y = (dropSlot < rows.Count ? rows[dropSlot].Top : contentH) - scroll;
                using (var pen = new Pen(p.Text, 2f * S)) g.DrawLine(pen, padL, y, Width - padL, y);
            }
            if (contentH > Height)
            {
                float th = Math.Max(16 * S, Height * (float)Height / contentH);
                float ty = (Height - th) * scroll / (contentH - Height);
                using (var b = new SolidBrush(Color.FromArgb(90, p.Muted)))
                using (var path = NoteForm.Round(new RectangleF(Width - 3 * S, ty, 2.5f * S, th), 1.2f * S)) g.FillPath(b, path);
            }
        }

        int RowAt(int y)
        {
            y += scroll;
            for (int k = 0; k < rows.Count; k++) if (y >= rows[k].Top && y < rows[k].Top + rows[k].Height) return k;
            return -1;
        }

        int Slot(int y)
        {
            y += scroll;
            for (int k = 0; k < rows.Count; k++) if (y < rows[k].Top + rows[k].Height / 2) return k;
            return rows.Count;
        }

        bool OnBox(int x) { return x < textX - (int)(2 * App.Current.S); }
        bool OnDelete(int x) { return x >= Width - delW; }

        protected override void OnMouseDown(MouseEventArgs e)
        {
            base.OnMouseDown(e);
            if (e.Button != MouseButtons.Left) return;
            if (editor != null) EndEdit(true);
            int k = RowAt(e.Y);
            if (k < 0) { f.FocusInput(); return; }
            if (e.Clicks == 2 && !OnBox(e.X) && !OnDelete(e.X)) { press = -1; BeginEdit(k); return; }
            press = k;
            pressPt = e.Location;
        }

        protected override void OnMouseMove(MouseEventArgs e)
        {
            base.OnMouseMove(e);
            if (press >= 0 && e.Button == MouseButtons.Left)
            {
                if (!dragging && !OnBox(pressPt.X) && Math.Abs(e.Y - pressPt.Y) > SystemInformation.DragSize.Height) dragging = true;
                if (dragging)
                {
                    if (e.Y < lineH) { scroll -= lineH / 2; Clamp(); }
                    else if (e.Y > Height - lineH) { scroll += lineH / 2; Clamp(); }
                    dropSlot = Slot(e.Y);
                    Cursor = Cursors.SizeNS;
                    Invalidate();
                    return;
                }
            }
            int r = RowAt(e.Y);
            bool x = r >= 0 && OnDelete(e.X);
            if (r != hover || x != hoverX) { hover = r; hoverX = x; Invalidate(); }
            Cursor = r >= 0 && (x || OnBox(e.X)) ? Cursors.Hand : Cursors.Default;
        }

        protected override void OnMouseUp(MouseEventArgs e)
        {
            base.OnMouseUp(e);
            int k = press;
            press = -1;
            if (dragging)
            {
                dragging = false;
                Cursor = Cursors.Default;
                int slot = dropSlot;
                dropSlot = -1;
                if (k >= 0 && k < rows.Count && slot >= 0) Reorder(rows[k].Item, slot);
                Invalidate();
                return;
            }
            if (e.Button != MouseButtons.Left || k < 0 || k >= rows.Count || RowAt(e.Y) != k) return;
            int idx = rows[k].Item;
            if (OnDelete(e.X)) { hover = -1; f.RemoveItem(idx); }
            else if (OnBox(e.X)) { Items[idx].Done = !Items[idx].Done; f.Changed(); }
        }

        protected override void OnMouseLeave(EventArgs e)
        {
            base.OnMouseLeave(e);
            if (hover != -1) { hover = -1; Invalidate(); }
        }

        protected override void OnMouseWheel(MouseEventArgs e)
        {
            base.OnMouseWheel(e);
            ScrollTo(scroll - (int)(e.Delta / 120f * lineH * 2));
        }

        void Reorder(int from, int slot)
        {
            int to = slot < rows.Count ? rows[slot].Item : rows[rows.Count - 1].Item + 1;
            if (to == from || to == from + 1) return;
            var it = Items[from];
            Items.RemoveAt(from);
            if (to > from) to--;
            Items.Insert(to, it);
            f.Changed();
        }

        void Later(MethodInvoker m)
        {
            if (IsHandleCreated && !IsDisposed) BeginInvoke(m);
        }

        void BeginEdit(int k)
        {
            var row = rows[k];
            var ed = new TextBox();
            ed.BorderStyle = BorderStyle.None;
            ed.Font = f.ItemFont;
            ed.BackColor = f.Pal.Field;
            ed.ForeColor = f.Pal.Text;
            ed.Text = Items[row.Item].Text;
            ed.Bounds = new Rectangle(textX, row.Top - scroll + vpad, Width - textX - delW, lineH);
            ed.KeyDown += delegate (object s, KeyEventArgs e)
            {
                if (e.KeyCode != Keys.Enter && e.KeyCode != Keys.Escape) return;
                e.SuppressKeyPress = true;
                bool commit = e.KeyCode == Keys.Enter;
                Later(delegate { if (editor == ed) EndEdit(commit); });
            };
            ed.LostFocus += delegate { Later(delegate { if (editor == ed) EndEdit(true); }); };
            editor = ed;
            editItem = row.Item;
            Controls.Add(ed);
            f.Activate();
            ed.Focus();
            ed.SelectAll();
            Invalidate();
        }

        public void EndEdit(bool commit)
        {
            if (editor == null) return;
            var ed = editor;
            int idx = editItem;
            editor = null;
            editItem = -1;
            if (commit && idx >= 0 && idx < Items.Count)
            {
                string t = ed.Text.Replace("\r", " ").Replace("\n", " ").Trim();
                if (t.Length == 0) f.RemoveItem(idx);
                else Items[idx].Text = t;
            }
            Controls.Remove(ed);
            ed.Dispose();
            f.Changed();
            f.FocusInput();
        }
    }
}
