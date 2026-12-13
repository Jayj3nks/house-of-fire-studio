# House of Fire Studio — Master Production Playbook

A practical, step-by-step creator guide for getting **cinema-grade video, photorealistic visuals, studio vocals, and original hip-hop/music tracks** out of **House of Fire Studio** on local NVIDIA GPUs.

---

## The Core Quality Pipeline

The single biggest quality leap in local AI video is **never relying on raw text-to-video alone**. Generate crisp, lossless hero frames first, animate from them, fix glitches surgically with `Retake`, lock your voices/beats natively, and finish cleanly in the Editor:

```mermaid
flowchart LR
    A["1. Style Bible & References"] --> B["2. Hero Keyframes (Flux 2 Klein 9B / Lossless PNG)"]
    B --> C["3. Animate (LTX-2.3 Distilled 1.1 / Optional Mature)"]
    C --> D{"Any Glitch or Short?"}
    D -- "Bad section" --> E["Studio -> Retake"]
    D -- "Need longer" --> F["Studio -> Extend / Blend"]
    D -- "Clean" --> G["4. Voice / Music / Finish (Sharpen, Upscale, Revoice)"]
    E --> G
    F --> G
    G --> H["5. Assemble & Export (Editor)"]
```

---

## Part 1 — Out-of-the-Box Studio Settings & Saved Presets

House of Fire Studio ships **pre-tuned** for top general-use quality on startup:
- **Video Codec:** `H.264 Quality 10` (`libx264_10`) — zero compression banding, full browser/Editor compatibility.
- **Image Codec:** `PNG (Lossless)` — zero JPEG artifacts on keyframes before video animation.
- **Audio Standalone Codec:** `WAV (Lossless)` — uncompressed voices, stems, and beats.
- **Hardware Auto-Tune:** `ON` (`INT8` quantization, `VRAM Safety = 0.80`, automatic MMGP offload profile for 8 GB, 12 GB, 16–20 GB, or 24+ GB GPUs).
  > **Why INT8?** Side-by-side quality testing on LTX-2.3 22B and Flux 2 Klein 9B shows virtually identical visual fidelity between INT8 and BF16 while cutting VRAM usage and download sizes nearly in half.
- **Director Engine:** `Director v2 = ON`, `Prompt Polish = Third Pass (Model-aware)`, local `Gemma 4 4B` LLM.
- **Voice & Music Built In:** `KugelAudio`, `Qwen3-TTS`, `Chatterbox`, `ACE-Step 1.5 XL SFT LM 4B`, `MMAudio v2`, `SeedVC Revoice`, and Video `Voice Reference (ID-LoRA) = ON`.
- **FlashVSR Upscaler:** `Sparse Attention Backend = Auto`, `Top-K Ratio = 1.5` (cleanly runs bundled Triton Sparse kernels without crashing on missing `SpargeAttn`).

### Recommended Reusable Studio Presets *(Studio → Advanced Settings → Presets & Adapters)*

Save these three presets for one-click switching:

| Preset Name | Model | Key Settings | Best For |
|---|---|---|---|
| **Max Detail (2-Stage)** *(Default Base)* | `LTX-2.3 Distilled 1.1 22B` | `1280×720`, `241` frames (~10s), Standard (2-Stage), `Stage 2 Steps = 5`, `Self Refiner = P2-Norm`, `Flow Shift = 5.0`, `Overlap = 25` | Sharpest faces, studio performances, dialogue, portraits |
| **Best Motion (3-Stage)** | `LTX-2.3 Distilled 1.1 22B` | `1280×768` *(128-aligned)*, Progressive (3-Stage), `Stage 1 Img Weight = 0.65`, `Stage 2 Steps = 5`, `Stage 3 Steps = 4`, `Self Refiner = P2-Norm` | Dancing, cyphers, fast camera whips, vehicles, action |
| **10Eros Reference (Opt-In Mature)** | `LTX-2.3 22B 10Eros v1.4` | `1280×720`, **Reference Pipeline (10Eros) = ON**, `Self Refiner = P2-Norm`, `Overlap = 25` | Private local mature scenes (only when Mature Mode is enabled) |

---

## Part 2 — Prompting Rules That Actually Move the Needle

### Keyframe Prompts (`Flux 2 Klein 9B`)
- Write **50–150 words** of grounded photographic or art-direction prose describing **one frozen moment**.
- Include lens/framing (`35mm anamorphic`, `85mm shallow depth of field`), lighting direction & color temperature, textures, environment, and visible subject traits.
- **Never** rely on character names alone and **never** include multi-step motion verbs in a still-image prompt.

### Narrative Video Prompts (`LTX-2.3 Distilled 1.1`)
- **Present tense, ONE continuous shot** — never write `"cut to"`, `"montage"`, or `"fade to"`.
- **Scale prompt length to clip length:**
  - `5s` clip → **2–3 sentences**
  - `10s` clip (`241` frames @ 25 fps — **sweet spot**) → **4–5 sentences**
  - `15–20s` clip (`361–481` frames) → **6–8 sentences**
- **Name specific camera movement:** `"slow dolly in"`, `"steady handheld tracking"`, `"low-angle orbit left"`, `"smooth crane rise"`.
- **Show emotion visually:** `"jaw tightens, eyes narrow under rim light"` instead of `"he feels intense"`.
- **Dialogue + Foley:** Put concise spoken lines in quotes with a delivery cue (`"Turn the drums up," he murmurs calmly`) plus natural sound cues (808 rumble, vinyl crackle, footsteps on rain-slick asphalt).

> **Avoid "The Stillness Trap":** Never write `"static hold"`, `"static shot"`, `"motionless"`, `"frozen"`, or stack `"slowly"` + `"barely"` + `"subtle"`. LTX-2.3 interprets stillness words literally and can freeze faces and mouths. For calm framing, write **`"camera locked on tripod"`** and explicitly name what stays alive (`"chest rises breathing, chain catches warm light, eyes blink naturally"`).

---

## Part 3 — Playbooks by Creative Style

### Playbook A — Hip-Hop & Music Videos (Built-In Beats + Video Sync)

House of Fire Studio includes **ACE-Step v1.5 XL SFT LM 4B** right inside the studio — and LTX-2.3 natively drives lip-sync and body rhythm from your audio track.

1. **Create or Load Your Track:**
   - **Built-in AI Track *(Studio → Voice & Music → Music, or Director → Song Setup)*:** Select **`ACE-Step v1.5 XL SFT LM 4B`**. Structure lyrics cleanly with `[Intro]`, `[Verse]`, `[Chorus]`, `[Bridge]`, `[Outro]` tags and specify style/tempo/drums in the style prompt (e.g., *"92 BPM gritty boom-bap hip-hop, dusty brass horn chop, punchy analog kick and crisp snare, deep 808 sub, confident male rap delivery, studio mastered"*).
   - **Your Own Beat/Song:** Upload any `.mp3` / `.wav` directly in **Director → Song Setup**.
2. **Lock Your Artist's Identity:**
   - Generate a lossless PNG artist reference in **Flux 2 Klein 9B** (or upload 1–3 clean photos of yourself) under **Director → References → Characters** (attach directly to `SPEAKER_01` when vocals are detected!).
3. **Follow the 4 Golden Music-Video Prompt Rules:**
   - **Keep shot prompts SHORT & kinetic (`15–40 words`):** Over-describing choreographed finger moves makes LTX-2.3 stiff and off-beat — let the audio drive rhythm!
   - **Use literal vocal verbs:** Always write **`rapping`**, **`singing`**, or **`lip-syncing`** on performance shots (never just `"performing"`).
   - **Mark silent cutaways explicitly:** On atmospheric b-roll during vocals (max ~1 in 4 shots, never two back-to-back), write **`"mouth stays closed, not singing, as the track plays"`**.
   - **Match clip length to beat energy:** `4–6s` kinetic shots for hook drops & cyphers; `10–18s` continuous takes for lyrical verses & choreography.

---

### Playbook B — Built-In Voice Synthesis, Voice Cloning & Revoice

Everything lives inside **Studio → `Voice & Music`** (no separate app required):

| Workflow | Engine | How to Use It Best |
|---|---|---|
| **Natural Dialogue & Narration** | `KugelAudio 0 Open 7B` | Supports two-speaker scripts (`Speaker 1:` / `Speaker 2:`) and optional reference audio cloning. Use `Manual Split` (blank lines) on long scripts to prevent pacing acceleration. |
| **Custom Character Voices** | `Qwen3-TTS` (`Base`, `CustomVoice`, `VoiceDesign`) & `Chatterbox` | Great for narrator voices, rap intro skits, radio drops, and stylized characters with emotional control. |
| **Voice Reference in Video** | `LTX-2.3 Voice Reference (ID-LoRA)` *(Enabled by default)* | Drop a clean ~5-second `.wav`/`.mp3` clip of a speaker directly inside **Studio → Video → Frames → Voice Reference** to hold vocal timbre across clips. |
| **Replace Voices in Existing Video** | `Revoice (SeedVC)` *(Auto-installed)* | Upload any finished video + 1 or 2 voice reference samples. House of Fire Studio automatically separates vocals from beats/SFX via RoFormer, converts *only* the vocals, and remixes over your untouched music bed! |
| **Sound Effects & Mix** | `MMAudio v2` + `Mixer` | Generate video-synced foley (cars, crowd hype, rain, studio switches) and balance stems before exporting. |

---

### Playbook C — Realistic Live-Action Videos

1. **Generate the Hero Frame First *(Studio → Image → `Flux 2 Klein 9B`, Lossless PNG, `1280×720`)*:**
   - Use grounded cinema vocabulary: focal length (`35mm`, `50mm prime`, `85mm`), real light sources (`sodium streetlamps`, `overcast skylight`, `practical tungsten`), authentic skin pores and natural fabric drape. Avoid `"8k hyperrealistic flawless"` buzzwords that cause glossy CGI plastic.
   - Need the **same character at a new angle or outfit**? Use **`Krea 2 Edit`** or **`Qwen Image Edit 2511`** (upload hero PNG, instruct only the pose/camera/location change).
2. **Animate in Video Mode *(Studio → Video → Frames → `LTX-2.3 Distilled 1.1`)*:**
   - Upload hero PNG as **Start Frame** (and optional **End Frame** to lock exact camera blocking).
   - Use **Max Detail (2-Stage)** (`Stage 2 Steps = 5`) for drama/portraits, or **Best Motion (3-Stage)** (`Stage 1 Img Weight = 0.60–0.70`) for fast movement.
3. **Finish *(Post Processing)*:**
   - Apply **`Cinematic`** (`Edge Sharpening 45%` + `Film Grain 0.12`).
   - Upscale final hero shots with **`VAE 1x (Refine)`** or **`FlashVSR 2x`** (`Auto` backend, `Top-K 1.5–2.0`).

---

### Playbook D — Animated & Stylized Videos (Anime, 2D Cel, 3D Stylized)

1. **Anchor the Art Medium in Keyframes First *(Flux 2 Klein 9B)*:**
   - Start every prompt with consistent medium tokens (e.g., `"1990s hand-drawn cel-shaded anime film still, crisp dark ink linework, painted gouache backgrounds"` or `"stylized 3D animated feature still, painterly textures, dramatic rim lighting"`).
   - Save your medium & palette rules into a **Style Bible** *(Director → Style Bibles → New)*.
2. **Animate with Strong Keyframe Weight:**
   - Always supply a **Start Frame** (and **End Frame** for dramatic poses). In 3-Stage mode, raise **Stage 1 Image Weight = `0.75–0.85`** and repeat your medium phrase briefly in the video prompt.
3. **Finish:** Use **`Clean`** (`40%` sharpen, `0` grain) for crisp modern anime/3D, or subtle `0.04–0.06` grain for vintage cel film.

---

### Playbook E — Short Films & Long Films (Multi-Minute Productions)

1. **World-Build First:** Create a dedicated **Project**, build a **Style Bible**, and generate 1 lossless PNG portrait per main character + 1 per core location.
2. **Plan & Continuity-Check in Director v2:** Attach character/location references, let Director write the shot breakdown, and run the **Continuity Panel** to fix gaze flips, wardrobe drift, or prop mismatches *before* rendering video.
3. **Two-Phase Render:** Generate & approve **all still Keyframes first**, then batch-render video clips (`5–10s` for crisp edited drama; `15–20s` for sustained dialogue takes).
4. **Long Continuous Takes (>20s):** Enable **Sliding Window** (`Window Size = 481`, `Overlap = 25`), writing one self-contained paragraph per window re-describing visible clothing/hair.
5. **Polish & Edit:** Fix bad segments with `Retake`, connect shots with `Extend`/`Blend`, match actor voices with `Revoice`, trim 4–8 stiff startup frames in **Editor**, add beats/foley, and export.

---

### Playbook F — Opt-In Mature Content (Private Local Use Only)

- **Mature Mode is OFF by default** and stays PG-13 unless explicitly enabled behind the UI disclaimer.
- Keep **LLM Provider** on **Local (`llama-server`)** — switching to a public cloud API automatically locks Mature Mode off.
- When opted in, **`LTX-2.3 22B 10Eros v1.4`** works best via **Image-to-Video (Start Frame PNG)** at `1280×720` (`5–10s` clips), with **Reference Pipeline (10Eros) = ON** and **Self Refiner = P2-Norm**. Describe starting pose, sequential physical motion, and natural audio in clear, direct English.

---

## Part 4 — Putting Yourself Accurately Into Videos

LTX-2.3 locks likeness best by animating from a **clean Flux 2 Klein / Krea 2 Edit / Qwen Image Edit hero PNG** rather than feeding raw selfies straight into video diffusion.

### Step 1: Pick 1–3 Clean Reference Photos (Quality > Quantity)

| Slot | Recommended Photo | Why |
|---|---|---|
| **Photo 1 (Required)** | Sharp chest-up front portrait in soft natural daylight (facing a window or open shade), neutral expression, eyes clear, `≥ 1024px` | Locks bone structure, eyes, hair, and skin tone |
| **Photo 2 (Recommended)** | 3/4 angle portrait (~35–45° head turn) in matching daylight & haircut | Prevents facial drift when your head turns on camera |
| **Photo 3 (Optional)** | Waist-up or full-body photo in simple fitted clothes | Anchors height and build for wide shots |

**Avoid:** Group photos, blurry night phone selfies, hats/sunglasses covering eyebrows, mirror selfies blocking your torso, heavy social filters, or mismatched hairstyles across uploads.

### Step 2: Upload & Prompt
- **Single Shot *(Studio → Image → Source / Reference Images)*:** Drop Photo 1 in Slot `1` (`Main`). Refer to yourself as **`"the man/woman from the reference image"`** (never your real name).
  - **#1 Identity Rule:** Do **not** name clothing garments unless you specifically want to *change* your outfit! If you mention `"wearing a red hoodie"`, the image model replaces what you're wearing in the photo.
  - Combine yourself + a real location? Put the **Location photo in Slot `1`** and **yourself in Slot `2`**, select **`Main Subject / Landscape followed by People / Objects`**, and prompt `"the man from image two standing in the street from image one..."`.
- **Multi-Shot Music Video / Film *(Director → References → Characters)*:** Upload Photo 1 on your character card (or `SPEAKER_01` for vocals). Always review generated keyframes before rendering video!

---

## Part 5 — Turning a Real Building Walkaround Video Into an AI Scene

Yes — you can walk around a real building recording on your phone and turn it directly into a cinematic AI scene!

### Method 1 — Exact Camera Path & 3D Architecture (`Control Video` — Built In)
1. **Film Cleanly:** Landscape (`16:9`), 24–30 fps, slow steady walk (two hands or gimbal; avoid jerky whip-pans), trimmed into **`5–15 second`** segments in clear daylight.
2. **Create a Styled Start Frame *(Recommended for 10× Detail)*:** Extract Frame 1 as PNG → upload to **Studio → Image (`Flux 2 Klein 9B`)** → transform into your target mood (e.g., *"rain-soaked neon midnight street with glowing gold reflections on wet asphalt, cinematic 35mm film still"*) → save PNG.
3. **Animate with `Control Video` *(Studio → Video → Frames)*:**
   - Select **`LTX-2.3 Distilled 1.1 22B`**, drop your styled PNG into **Start Frame**, upload your walkaround `.mp4` into **Control Video**.
   - Pick control type:
     - **`Temporal Depth + Edges`** — **Best for buildings!** Preserves crisp architectural lines, windows, roofs, and smooth 3D parallax.
     - **`Transfer Depth (Temporal)`** — Keeps 3D camera path & building volume while radically redesigning the facade (e.g., modern building → sci-fi fortress or ancient ruin).
     - **`Motion + Temporal Depth`** — Best when a person is walking/performing inside the walkaround shot too.
   - Generate at `1280×720` with matching clip length (`≤ 15s`).

### Method 2 — Brand-New Cinematic Camera Angles Around Your Real Building
1. Extract **3–4 sharp still frames** from different sides of your walkaround video (front wide, 3/4 corner, doorway detail, street view).
2. Upload them under **Director → References → Locations** (or use one as Image `1` + yourself as Image `2` in **Studio → Image**) so House of Fire Studio generates completely new crane, drone, or close-up shots grounded in your real building!

---

## Part 6 — Troubleshooting Cheat Sheet

| Symptom | Exact Fix |
|---|---|
| **Slightly soft details** | Keep `Stage 2 Steps = 5–6`, enable **Post Processing → `Cinematic`** (`45%` sharpen + `0.12` grain), keep `H.264 Quality 10`, and optionally run **`VAE 1x (Refine)`** or **`FlashVSR 2x`**. |
| **Frozen/stiff motion or weak lip-sync** | Strip stillness words (`static`, `still`, `motionless`, `barely`). Switch to **Progressive (3-Stage)** with `Stage 1 Img Weight = 0.55–0.65`, or raise `Flow Shift` to `5.5–6.5`. For music videos, keep prompts 15–35 words with literal `rapping`/`singing`. |
| **Face or outfit drifts** | Use **Lossless PNG** keyframes (`Flux 2 Klein 9B`), use **Start + End Frames**, enable **Self Refiner = `P2-Norm`**, and keep clips `≤ 10s`. |
| **Visible seam on >20s clips** | Keep `Sliding Window Overlap = 25`, `Window Size = 481`, and describe visible traits cleanly in each window paragraph. |
| **2-second glitch in a great take** | Send clip to **Studio → Video → `Retake`** and regenerate only the glitch window. |
| **FlashVSR `SpargeAttn` error** | Set **Configurations → Hardware → FlashVSR → Sparse Attention Backend = `Auto`**. |
| **CUDA OOM on heavy shot** | Stay at **`1280×720`** (upscale afterward), keep clips `≤ 241` frames, keep **Hardware Auto-Tune = ON** (`INT8`), or lower `VRAM Safety Coef` from `0.80` to `0.70` when stacking multiple LoRAs. |
