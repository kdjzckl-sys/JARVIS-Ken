// ScrollTest -- proves StickyTodo's keyboard scrolling on a list longer than the window.
// Compiled together with ..\StickyTodo.cs by ..\test.ps1 (entry point StickyTodo.ScrollTest).
//
// It never runs the real App constructor: no tray icon, no note file is read or written, no window is shown,
// and no keystroke leaves this process. Keys go into the WinForms pipeline of a hidden note through
// Control.PreProcessMessage, the same path a real key takes (ProcessCmdKey, IsInputKey, ProcessDialogKey).
// C# 5 and ASCII only, like StickyTodo.cs.
using System;
using System.Collections;
using System.Collections.Generic;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Runtime.Serialization;
using System.Windows.Forms;

namespace StickyTodo
{
    static class ScrollTest
    {
        const BindingFlags Any = BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public;
        const int WM_KEYDOWN = 0x100;
        static int fails;

        [DllImport("user32.dll")] static extern IntPtr SendMessage(IntPtr hWnd, int msg, IntPtr wParam, IntPtr lParam);

        [STAThread]
        static int Main()
        {
            // An App shell carrying only what a note touches: the DPI scale and the dirty set.
            var app = (App)FormatterServices.GetUninitializedObject(typeof(App));
            typeof(App).GetField("S", Any).SetValue(app, 1f);
            typeof(App).GetField("dirty", Any).SetValue(app, new HashSet<Note>());
            App.Current = app;

            var n = new Note();
            n.Id = "scroll-test";
            n.FilePath = "never-written";
            n.X = 0; n.Y = 0; n.W = 210; n.H = 230;
            for (int i = 1; i <= 40; i++)
                n.Items.Add(new Item { Text = "Test task " + i + (i % 7 == 0 ? " with a longer line that wraps onto a second row in a narrow note" : "") });

            var f = new NoteForm(n);
            var list = (ListPanel)Get(f, "list");
            var input = (TextBox)Get(f, "input");
            IntPtr unused = input.Handle; // creates the window handles; the note stays hidden
            list.Reflow();

            int view = list.Height, content = (int)Get(list, "contentH");
            int lineH = (int)Get(list, "lineH"), vpad = (int)Get(list, "vpad");
            int max = content - view, page = Math.Max(lineH, view - lineH - 2 * vpad);
            Console.WriteLine("40 tasks, content " + content + " px in a " + view + " px view (max scroll " + max + ", page " + page + ")");
            Check("the list is longer than the window", content > view);

            Check("Down from the add box is taken by the list", Press(input, Keys.Down));
            Check("Down moves exactly one task (scroll = top of task 2)", Scroll(list) == Top(list, 1));
            Press(input, Keys.Down); Press(input, Keys.Down);
            Check("Down x3 lands on task 4", Scroll(list) == Top(list, 3));
            Press(input, Keys.Up);
            Check("Up goes back one task", Scroll(list) == Top(list, 2));

            Press(input, Keys.Home);
            for (int i = 0; i < 6; i++) Press(input, Keys.Down);
            int before = Scroll(list);
            Press(input, Keys.Down);
            int jump = Scroll(list) - before;
            Check("a wrapped task is still one press (" + jump + " px, taller than a one-line row of " + (lineH + 2 * vpad) + " px)",
                before == Top(list, 6) && Scroll(list) == Top(list, 7) && jump > lineH + 2 * vpad);

            Press(input, Keys.Home); Press(input, Keys.Down); Press(input, Keys.Down);
            int mid = Scroll(list);
            Check("PageDown moves one page", Press(input, Keys.PageDown) && Scroll(list) == Math.Min(mid + page, max));
            Check("PageUp comes back", Press(input, Keys.PageUp) && Scroll(list) == mid);
            Check("End (empty add box) goes to the bottom", Press(input, Keys.End) && Scroll(list) == max);
            Press(input, Keys.Down);
            Check("Down at the bottom stays put", Scroll(list) == max);
            Check("Home (empty add box) goes to the top", Press(input, Keys.Home) && Scroll(list) == 0);
            Press(input, Keys.Up);
            Check("Up at the top stays put", Scroll(list) == 0);

            // Typing in the add box: Home/End belong to the caret, Up/Down still scroll, Ctrl+Home/End scroll.
            for (int i = 0; i < 5; i++) Press(input, Keys.Down);
            int at = Scroll(list);
            input.Text = "draft";
            input.SelectionStart = 5;
            Check("Home with text typed is NOT taken by the list", !Press(input, Keys.Home) && Scroll(list) == at);
            SendMessage(input.Handle, WM_KEYDOWN, (IntPtr)(int)Keys.Home, IntPtr.Zero);
            Check("...it moves the add-box caret to the start instead", input.SelectionStart == 0);
            Check("Down with text typed still scrolls", Press(input, Keys.Down) && Scroll(list) > at);
            Check("Ctrl+End with text typed scrolls to the bottom", Cmd(f, Keys.Control | Keys.End) && Scroll(list) == max);
            Check("Ctrl+Home with text typed scrolls to the top", Cmd(f, Keys.Control | Keys.Home) && Scroll(list) == 0);
            Check("the typed text is untouched", input.Text == "draft");
            input.Text = "";

            // Editing a task in place: every arrow is the caret's, nothing scrolls.
            for (int i = 0; i < 3; i++) Press(input, Keys.Down);
            at = Scroll(list);
            Call(list, "BeginEdit", 3);
            var editor = (TextBox)Get(list, "editor");
            Check("task editor opened", editor != null);
            Check("Down inside the task editor does not scroll", !Press(editor, Keys.Down) && Scroll(list) == at);
            Check("PageDown inside the task editor does not scroll", !Press(editor, Keys.PageDown) && Scroll(list) == at);
            Check("End inside the task editor does not scroll", !Press(editor, Keys.End) && Scroll(list) == at);
            list.EndEdit(false);

            // Renaming the note: same rule.
            Call(f, "BeginRename");
            var title = (TextBox)Get(f, "titleEdit");
            Check("Down inside the title box does not scroll", title != null && !Press(title, Keys.Down) && Scroll(list) == at);
            Call(f, "EndRename", false);

            n.Min = true;
            Check("a collapsed note ignores scroll keys", !Press(input, Keys.Down) && Scroll(list) == at);
            n.Min = false;

            Call(list, "OnMouseWheel", new MouseEventArgs(MouseButtons.None, 0, 5, 5, -120));
            Check("the mouse wheel still scrolls", Scroll(list) == Math.Min(at + lineH * 2, max));

            Check("no note file was written", !System.IO.File.Exists(n.FilePath));
            f.Dispose();
            Console.WriteLine(fails == 0 ? "ALL PASS" : fails + " FAILED");
            return fails;
        }

        static void Check(string what, bool ok)
        {
            Console.WriteLine((ok ? "PASS  " : "FAIL  ") + what);
            if (!ok) fails++;
        }

        // A WM_KEYDOWN through the control's own preprocessing; true means something before the edit box took it.
        static bool Press(Control target, Keys k)
        {
            var m = Message.Create(target.Handle, WM_KEYDOWN, (IntPtr)(int)k, IntPtr.Zero);
            return target.PreProcessMessage(ref m);
        }

        // Modifier keys are read from the real keyboard, so Ctrl chords go straight to the note's ProcessCmdKey.
        static bool Cmd(NoteForm f, Keys keyData)
        {
            var m = Message.Create(f.Handle, WM_KEYDOWN, (IntPtr)(int)(keyData & Keys.KeyCode), IntPtr.Zero);
            var args = new object[] { m, keyData };
            return (bool)typeof(NoteForm).GetMethod("ProcessCmdKey", Any).Invoke(f, args);
        }

        static object Get(object o, string name) { return o.GetType().GetField(name, Any).GetValue(o); }

        static void Call(object o, string name, params object[] args)
        {
            foreach (var mi in o.GetType().GetMethods(Any))
                if (mi.Name == name && mi.GetParameters().Length == args.Length) { mi.Invoke(o, args); return; }
            throw new MissingMethodException(o.GetType().Name, name);
        }

        static int Scroll(ListPanel l) { return (int)Get(l, "scroll"); }

        static int Top(ListPanel l, int k)
        {
            object row = ((IList)Get(l, "rows"))[k];
            return (int)row.GetType().GetField("Top").GetValue(row);
        }
    }
}
