"""Word-timestamped transcript of a.wav files written by breakdown.py, using the jarvis-voice venv's faster-whisper
(base.en, already downloaded). One model load, files done sequentially, CPU int8, 1 thread pair to stay light.
usage: <jarvis-voice venv python> transcribe.py <media_dir> [<media_dir> ...]
Writes transcript.json next to each a.wav: segments with start/end and words with start/end."""
import json, os, sys
from faster_whisper import WhisperModel

sys.stdout.reconfigure(encoding='utf-8')
m = WhisperModel('base.en', device='cpu', compute_type='int8', cpu_threads=2, num_workers=1)
for d in sys.argv[1:]:
    wav = os.path.join(d, 'a.wav')
    if not os.path.exists(wav):
        print('no audio', d); continue
    segs, info = m.transcribe(wav, word_timestamps=True, vad_filter=True, beam_size=1)
    out = []
    for s in segs:
        out.append({'start': round(s.start, 2), 'end': round(s.end, 2), 'text': s.text.strip(),
                    'no_speech_prob': round(s.no_speech_prob, 3),
                    'words': [{'w': w.word, 's': round(w.start, 2), 'e': round(w.end, 2)} for w in (s.words or [])]})
    json.dump({'segments': out, 'duration': info.duration}, open(os.path.join(d, 'transcript.json'), 'w', encoding='utf-8'), indent=1)
    print(d, len(out), 'segments |', ' '.join(x['text'] for x in out)[:300])
