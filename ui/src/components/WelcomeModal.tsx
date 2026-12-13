import { useState } from 'react'
import { Download, Cpu, ShieldAlert, Music, SlidersHorizontal } from 'lucide-react'

const SEEN_KEY = 'house-of-fire_welcome_seen_v1'

/**
 * WelcomeModal — a one-time first-run intro for House of Fire Studio.
 * Highlights the all-in-one video/image/voice/music workflow, quality-first
 * defaults, on-demand model downloads, and non-commercial attribution.
 */
export function WelcomeModal() {
  const [open, setOpen] = useState(() => localStorage.getItem(SEEN_KEY) !== '1')

  if (!open) return null

  const dismiss = () => {
    localStorage.setItem(SEEN_KEY, '1')
    setOpen(false)
  }

  return (
    <div className="fixed inset-0 z-[120] flex items-center justify-center bg-black/70 p-4" onClick={dismiss}>
      <div
        className="bg-bg-secondary border border-border rounded-2xl shadow-2xl w-[540px] max-w-[94vw] max-h-[88vh] overflow-y-auto"
        onClick={e => e.stopPropagation()}
      >
        {/* Header */}
        <div className="px-6 pt-6 pb-4 flex items-start gap-3">
          <img
            src="/house-of-fire-icon.svg"
            alt="House of Fire Studio"
            className="w-11 h-11 rounded-xl shrink-0 border border-border"
          />
          <div className="flex-1">
            <h2 className="text-base font-bold tracking-wide uppercase text-text-primary">
              Welcome to House of Fire Studio
            </h2>
            <p className="text-xs text-text-muted mt-0.5">
              Your local hip-hop creative studio for video, images, voice, and music — including
              a Director mode that plans a complete music video or short film from one idea.
            </p>
          </div>
        </div>

        {/* Points */}
        <div className="px-6 pb-2 space-y-3.5">
          <Row icon={<Music size={16} className="text-accent-warm" />} title="Video, Image, Voice & Music built in">
            Everything lives under one roof: <span className="text-text-secondary">LTX-2.3</span> video,{' '}
            <span className="text-text-secondary">Flux 2 Klein</span> visuals,{' '}
            <span className="text-text-secondary">KugelAudio / Qwen3-TTS / Chatterbox</span> voices,{' '}
            <span className="text-text-secondary">ACE-Step 1.5</span> music, Voice Reference, and{' '}
            <span className="text-text-secondary">Revoice</span> — no separate audio tools required.
          </Row>
          <Row icon={<SlidersHorizontal size={16} className="text-accent-blue" />} title="Tuned out of the box for top quality">
            Starts with <span className="text-text-secondary">H.264 Quality 10</span> video,{' '}
            <span className="text-text-secondary">Lossless PNG</span> keyframes,{' '}
            <span className="text-text-secondary">1280×720</span> LTX-2.3 defaults, safe{' '}
            <span className="text-text-secondary">FlashVSR Auto</span> upscaling, and automatic GPU memory tuning.
          </Row>
          <Row icon={<Download size={16} className="text-accent-blue" />} title="Models download once on first use">
            The repo stays lightweight without model weights. The first time you use a model
            (or run the included starter bundle script), its weights download once from Hugging Face.
            Watch progress at the bottom-right; later runs start fast.
          </Row>
          <Row icon={<Cpu size={16} className="text-accent-warm" />} title="Director runs on a local LLM">
            Director mode plans scenes and lyrics with a local language model (Gemma 4, ~5 GB)
            so your projects stay private on your machine.
          </Row>
          <Row icon={<ShieldAlert size={16} className="text-red-400" />} title="Mature mode is off by default">
            Adult content generation is an explicit opt-in behind a disclaimer in
            Project Setup / Configurations. Leave it off to keep content PG-13.
          </Row>
        </div>

        {/* Footer */}
        <div className="px-6 py-4 border-t border-border/50 mt-2 flex items-center justify-between gap-3">
          <p className="text-2xs text-text-muted leading-snug">
            Free &amp; non-commercial. Based on{' '}
            <a
              href="https://github.com/yuri-schmaltz/cue_studio"
              target="_blank"
              rel="noreferrer"
              className="text-text-secondary underline hover:text-text-primary"
            >
              Cue Studio
            </a>{' '}
            &amp;{' '}
            <a
              href="https://github.com/deepbeepmeep/Wan2GP"
              target="_blank"
              rel="noreferrer"
              className="text-text-secondary underline hover:text-text-primary"
            >
              WanGP
            </a>{' '}
            (WanGP Non-Commercial License 1.1).
          </p>
          <button
            onClick={dismiss}
            className="px-5 py-2 text-xs bg-accent-blue text-white rounded-lg hover:bg-accent-blue-hover transition-colors font-semibold shrink-0"
          >
            Enter Studio
          </button>
        </div>
      </div>
    </div>
  )
}

function Row({ icon, title, children }: { icon: React.ReactNode; title: string; children: React.ReactNode }) {
  return (
    <div className="flex items-start gap-3">
      <div className="w-8 h-8 rounded-lg bg-bg-tertiary/60 flex items-center justify-center shrink-0 mt-0.5">
        {icon}
      </div>
      <div className="flex-1">
        <div className="text-xs font-medium text-text-primary">{title}</div>
        <div className="text-xs text-text-muted mt-0.5 leading-relaxed">{children}</div>
      </div>
    </div>
  )
}
