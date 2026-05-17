import { Clock } from "./Clock";
import { ModeToggle } from "./ModeToggle";
import { SoundToggle } from "./SoundToggle";
import { SyncBadge } from "./SyncBadge";

interface Props {
  syncPath: string;
  syncReadable: boolean;
  syncMtime: string | null;
}

export function Header(props: Props) {
  return (
    <header className="relative z-10 flex items-center justify-between border-b border-[color:var(--line)] bg-[color:var(--bg)]/70 px-5 py-3 backdrop-blur-sm">
      <div className="flex items-center gap-3">
        <div className="flex items-center gap-2">
          <span className="reactor" aria-hidden />
          <span className="text-[15px] font-semibold tracking-[0.28em] text-[color:var(--fg)]">
            JARVIS
          </span>
        </div>
        <span className="hidden h-4 w-px bg-[color:var(--line)] md:block" />
        <Clock />
      </div>
      <div className="flex items-center gap-4">
        <SyncBadge
          vaultPath={props.syncPath}
          readableNow={props.syncReadable}
          newestFileMtime={props.syncMtime}
        />
        <SoundToggle />
        <ModeToggle />
      </div>
    </header>
  );
}
