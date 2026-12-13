<p align="center">
  <img src="ui/public/house-of-fire-icon.svg" alt="House of Fire Studio" width="112" height="112" />
</p>

<h1 align="center">HOUSE OF FIRE STUDIO</h1>

<p align="center">
  <strong>A free, non-commercial, hip-hop themed local AI studio for Video, Image, Voice, and Music creation.</strong><br/>
  Built on <a href="https://github.com/yuri-schmaltz/cue_studio">Cue Studio</a> &amp; <a href="https://github.com/deepbeepmeep/Wan2GP">WanGP</a> — tuned out of the box for maximum quality on local NVIDIA GPUs.
</p>

<p align="center">
  <a href="#computer-requirements">Requirements</a> ·
  <a href="#download--install">Download &amp; Install</a> ·
  <a href="#whats-included-out-of-the-box">What's Included</a> ·
  <a href="#quick-start-how-tos">Quick-Start How-Tos</a> ·
  <a href="docs/HOUSE_OF_FIRE_GUIDE.md">Full Production Playbook</a> ·
  <a href="#license--attribution">Non-Commercial License</a>
</p>

---

## What Is House of Fire Studio?

**House of Fire Studio** is an all-in-one local AI filmmaking and music-video suite styled with a bold **hip-hop studio theme** (deep vinyl obsidian, blazing crimson-ember accents, and 24K studio gold — plus a **Gold Vinyl** daylight theme and 4 additional built-in themes).

Unlike fragmented AI toolchains that force you to install separate apps for video, images, vocals, and beats, **House of Fire Studio brings Video, Image, Voice, and Music together under one roof** — completely local on your PC, with zero subscriptions and zero cloud lock-in.

> **Important (Non-Commercial Free Release):** House of Fire Studio is **not sold** and is shared strictly for **free, non-commercial use** under the **WanGP Non-Commercial Evaluation License 1.1**. See [License & Attribution](#license--attribution).

---

## What's Included Out of the Box

### 1. Hip-Hop "House of Fire" Studio Interface
- **Default Theme:** `House of Fire (Hip-Hop)` — deep vinyl obsidian canvas, ember-crimson gradients, 24K studio gold progress/selection highlights, and animated conic spotlight frames.
- **Daylight Companion:** `Gold Vinyl` light theme (plus `Golden Hour`, `Classic`, `Onyx`, and `Blender` themes in **Configurations → General**).
- **Full Creative Workspace:** **Projects**, **Wizard**, **Director**, **Studio**, **Editor**, **Medias**, **Queue**, and **Configurations**.

### 2. Video, Image, Voice & Music — Built In Together (Not Separate)
- **Video Generation & Editing:** `LTX-2.3 Distilled 1.1 22B` (native synchronized audio + video), `LTX-2.5`, `MiniMax H3`, `SCAIL-2` character animation, plus `Retake`, `Extend`, `Blend`, `Control Video` (3D depth + edges + pose), `Upscale`, and `Film Grain`.
- **Image Generation & Editing:** `Flux 2 Klein 9B` (fast, photorealistic keyframes & reference consistency), `Krea 2` (RAW/Turbo/Edit), and optional `Qwen Image Edit 2511`.
- **Voice & Speech (Built In):** `KugelAudio 0 Open 7B` (dialogue & voice cloning), `Qwen3-TTS` (Base, CustomVoice, VoiceDesign), `Chatterbox`, **Video Voice Reference (ID-LoRA)** enabled by default, and **Revoice (`SeedVC`)** automatically installed for replacing/matching actor & vocalist voices in existing videos.
- **Music & SFX (Built In):** `ACE-Step v1.5 XL SFT LM 4B` (full songs with lyrics, vocals & hip-hop beats), `ACE-Step Turbo`, `MiniMax Music 3`, `YuE`, `MMAudio v2` synchronized sound effects, and a built-in **Audio Mixer**.
- **AI Director Mode (Local LLM):** Plans full music videos (with automatic beat/vocal/section analysis) or multi-shot short films locally via `Gemma 4 4B` (`llama-server`).

### 3. Pre-Tuned Best General-Use Settings at Startup
House of Fire Studio starts pre-configured with verified quality-first defaults so you don't have to hunt through hidden menus:

| Setting | Startup Default | Why It Matters |
|---|---|---|
| **Video Output Codec** | **`H.264 Quality 10`** (`libx264_10`) | Eliminates compression banding while staying 100% browser & Editor compatible |
| **Image Output Codec** | **`PNG (Lossless)`** (`png`) | Keeps hero keyframes razor-sharp before feeding into Image-to-Video |
| **Audio Standalone Codec** | **`WAV (Lossless)`** (`wav`) | Studio-grade uncompressed audio for voices, beats, and mastering |
| **Default Video Model** | **`LTX-2.3 Distilled 1.1 22B`** (`1280×720`, `241` frames / ~10s, `8` steps, `Stage 2 Steps = 5`, `Flow Shift = 5.0`, `Sliding Window Overlap = 25`) | Crisp 720p widescreen, high facial detail, and seamless long takes |
| **Default Image Model** | **`Flux 2 Klein 9B`** (`1280×720`, `4` steps) | Matches 16:9 video resolution immediately |
| **Default Music Model** | **`ACE-Step v1.5 XL SFT LM 4B`** (`30` steps, `CFG 7.0`) | Highest-quality lyrical & instrumental song generation |
| **Default Voice Engines** | **`KugelAudio 0 Open`**, **`Qwen3-TTS`**, **`Chatterbox`**, **`SeedVC Revoice`**, **`Voice Reference = ON`** | Speech, singing/voice conversion, and ID-LoRA voice conditioning ready immediately |
| **FlashVSR Upscaler** | **`Backend = Auto`**, **`Top-K Ratio = 1.5`** | Uses bundled Triton Sparse kernels reliably (avoids missing `SpargeAttn` crashes) |
| **Hardware Auto-Tune** | **`ON`** (`INT8` quantization, `VRAM Safety = 0.80`) | Automatically picks the optimal MMGP VRAM/RAM offload profile for your exact GPU |
| **Mature / Adult Mode** | **`OFF` by default** | Keeps content PG-13 unless you explicitly opt in behind the age/legal disclaimer |

### 4. Included Stability Fixes
- **Workstation / Ampere GPU Detection Fix (`app/setup.py`):** Prevents NVIDIA cards containing `"50"` in their name (such as **RTX A4500**, **RTX A5000**, **RTX 3050**, **RTX 2050**) from being misclassified as Blackwell RTX 50-series CUDA 13.0 GPUs.
- **Director v2 Short Film Fix (`app/launch.py`):** Fixes the upstream HTTP 400 validation bug when planning Story Short Films in Director Mode.

---

## Computer Requirements

> **Why aren't the AI models inside this GitHub repository?**  
> AI model checkpoints range from **5 GB to 40+ GB each** (a full multi-model library exceeds 150 GB), while GitHub enforces a 100 MB file limit. This repository contains the complete **House of Fire Studio** application, hip-hop theme, installers, and guides (~45 MB). Model weights download automatically once from Hugging Face when you first use a feature — or all at once via the included starter bundle script.

### Hardware Tiers

| Component | Minimum (Entry Creator) | Recommended (Sweet Spot) | Studio / Enthusiast |
|---|---|---|---|
| **GPU (NVIDIA CUDA)** | **8–12 GB VRAM** (RTX 3060 12GB, RTX 4060 Ti, RTX 3070) | **16–20 GB VRAM** (RTX 4070 Ti Super, RTX 4080, **RTX A4500 20GB**, RTX 3090) | **24+ GB VRAM** (RTX 3090 / 4090 / 5090 / RTX A6000) |
| **System RAM** | **16 GB** (32 GB strongly preferred for 22B video offloading) | **32 GB** | **64 GB+** |
| **Free SSD Storage** | **80 GB free** (Core Video + Image + Voice + Music) | **150 GB free** (NVMe SSD recommended + rendering headroom) | **250+ GB free** (Multiple video/music/LoRA libraries) |
| **CPU** | 6-core modern x86_64 | 8+ core modern x86_64 | 12+ core modern x86_64 |
| **Operating System** | Windows 10/11 (64-bit) or Linux (Ubuntu 22.04/24.04) | Windows 11 or Ubuntu 24.04 LTS | Windows 11 or Ubuntu 24.04 LTS |
| **NVIDIA Drivers** | Driver **550+** (CUDA 12.6 / 12.8; CUDA 13.0 for RTX 50-series) | Latest Studio / Game Ready Driver | Latest Studio / Game Ready Driver |

### Required Software Prerequisites
1. **Git** — [git-scm.com](https://git-scm.com/)
2. **Python 3.10 or 3.11** *(recommended: Python 3.11)* — [python.org](https://www.python.org/downloads/) (check **"Add Python to PATH"** on Windows)
3. **Node.js 22 LTS** *(with `npm`)* — [nodejs.org](https://nodejs.org/)
4. **FFmpeg** *(in system `PATH` — required for video export, audio mixing, and Revoice)*:
   - Windows: `winget install Gyan.FFmpeg`
   - Ubuntu/Debian: `sudo apt-get install -y ffmpeg`

### Approximate One-Time Model Storage Sizes (INT8 Default)

| Starter Component | Model | Approx. Size | Downloaded When? |
|---|---|---|---|
| **Video Engine** | `LTX-2.3 Distilled 1.1 22B` + VAE / Audio VAE / Text Encoder | ~30–35 GB | First video or Starter Bundle |
| **Image Engine** | `Flux 2 Klein 9B` | ~10–14 GB | First image or Starter Bundle |
| **Director Local LLM** | `Gemma 4 4B Heretic` + `llama-server` | ~5 GB | First Director run |
| **Voice / Speech (Built In)** | `KugelAudio 0 Open` + `Qwen3-TTS` + `SeedVC Revoice` | ~10–14 GB | First voice/revoice or Starter Bundle |
| **Music Engine (Built In)** | `ACE-Step v1.5 XL SFT LM 4B` | ~9–12 GB | First song or Starter Bundle |
| **Working Headroom** | Projects, renders, keyframes, temp exports | **30–40 GB+** | Keep free at all times |

---

## Download & Install

### Option A — Download via Git (Recommended)

```bash
git clone https://github.com/Jayj3nks/house-of-fire-studio.git
cd house-of-fire-studio
```

### Option B — Direct Download (No Git Required for Download)
1. Open the [**Releases**](https://github.com/Jayj3nks/house-of-fire-studio/releases) page (or click **Code → Download ZIP**).
2. Extract `house-of-fire-studio` to a short path with no special characters (for example: `C:\HouseOfFireStudio` on Windows or `~/house-of-fire-studio` on Linux).

---

### Windows 10 / 11 Setup (One-Click)

1. Open the extracted `house-of-fire-studio` folder.
2. Double-click **`install_house_of_fire.bat`**.
   - Automatically creates `app\env`, installs GPU-matched PyTorch + dependencies, clones **SeedVC Revoice**, builds the **House of Fire** UI, and asks if you want to pre-download the **All-In-One Starter Pack (Video + Image + Voice + Music)** right away (or download models on first click).
3. Double-click **`launch_house_of_fire.bat`**.
4. Your browser opens automatically to **`http://127.0.0.1:7860/`**.

> **Optional CLI Pre-Download Anytime (Video + Image + Voice + Music):**
> ```powershell
> .\app\env\Scripts\python.exe .\scripts\download_starter_bundle.py
> ```
> Use `--dry-run` to preview files first, `--tier audio` for Voice + Music only, or `--tier core` for Video + Image only.

---

### Linux Setup (One-Shot)

```bash
chmod +x install.sh start.sh stop.sh
./install.sh --launch
```

Then open **`http://127.0.0.1:7860/`**.  
To start again later: `./start.sh` · To stop cleanly: `./stop.sh`.

---

## Quick-Start How-Tos

For the complete deep-dive guide (including exact presets, prompting rules, and troubleshooting), read **[`docs/HOUSE_OF_FIRE_GUIDE.md`](docs/HOUSE_OF_FIRE_GUIDE.md)**.

### 1. Create a Hip-Hop Music Video (Built-In Song + Video)
1. Click **Projects → New Project** and name your track.
2. Open **Director** → pick **Music Video**.
3. Either **Generate a Song** directly inside House of Fire Studio using **`ACE-Step v1.5 XL SFT LM 4B`** (write your lyrics + hip-hop vibe, e.g. boom-bap / trap / 808s) **or** upload your own `.mp3` / `.wav` beat.
4. Under **References → Characters**, upload a clean photo of your artist (or generate one in **Studio → Image → Flux 2 Klein 9B**).
5. Let Director analyze the beats, sections, and vocals, generate all **Keyframes first**, approve them, then render video clips and finish in **Editor**.
   - **Pro Tip:** Keep music-video shot prompts **short (15–40 words)** and use literal words like **`rapping`**, **`singing`**, or **`lip-syncing`** on performance shots.

### 2. Generate Voices, Voice Cloning & Revoice (Built In)
1. Go to **Studio** → click the **`Voice & Music`** tab.
2. Choose your workflow from the audio selector:
   - **`Speech`:** Generate narration, spoken hooks, or cloned voices with **KugelAudio 0 Open**, **Qwen3-TTS**, or **Chatterbox**.
   - **`Music`:** Generate full vocal or instrumental beats with **ACE-Step 1.5 XL SFT LM 4B**, **MiniMax Music 3**, or **YuE**.
   - **`Sound Effects`:** Add foley & atmosphere synced to video with **MMAudio v2**.
   - **`Mixer`:** Blend vocals, beats, and SFX directly in Studio.
   - **`Revoice`:** Replace 1 or 2 voices in any generated video using a ~5–10s reference recording (via built-in **SeedVC**, automatically preserving background beats/music!).
3. In **Studio → Video → Frames**, **Voice Reference (ID-LoRA)** is enabled by default so you can drop a ~5-second voice sample directly into video generation.

### 3. Get the Highest-Quality Realistic or Animated Videos
- **Never rely on raw Text-to-Video alone.** Generate a crisp **Lossless PNG** hero frame first in **Studio → Image (`Flux 2 Klein 9B`, `1280×720`)**, then animate it in **Studio → Video → Frames (`LTX-2.3 Distilled 1.1`)**.
- **Avoid the "Stillness Trap":** Never write `"static shot"`, `"still"`, or `"motionless"` in LTX-2.3 prompts — describe `"camera locked on tripod"` and explicitly name subtle living motion (breathing, hair, lights, eyes).
- **Fix glitches surgically:** If 2 seconds of a 10-second clip look off, send it to **Studio → Video → `Retake`** and regenerate only that time window.
- **Finish like cinema:** Use **Post Processing → `Cinematic`** (`45%` edge sharpening + `0.12` film grain) and optionally upscale with **`VAE 1x (Refine)`** or **`FlashVSR 2x`** (`Auto` backend).

### 4. Put Yourself Accurately Into Videos
- Use **1 to 3 crisp daylight photos** of yourself (1 sharp chest-up front portrait + 1 three-quarter angle + optional full-body). Avoid blurry dark selfies, hats/sunglasses, or group photos.
- Drop them into **Studio → Image → Source / Reference Images** (or **Director → References → Characters**), refer to yourself as `"the man/woman from the reference image"`, generate a lossless PNG keyframe, and animate that PNG in LTX-2.3.
- **Identity Rule:** Don't name clothing garments in the image prompt unless you specifically want to *change* your outfit.

### 5. Turn a Real Phone Walkaround Video Into an AI Scene
1. Record a smooth, slow landscape (`16:9`) phone clip (`5–15 seconds`) walking around a building or street in clear daylight.
2. *(Recommended)* Grab Frame 1 as a PNG, restyle it in **Studio → Image (`Flux 2 Klein 9B`)** into your target look (e.g., neon midnight cypher, cyberpunk alley, cinematic dusk), and drop it into **Start Frame**.
3. Open **Studio → Video → Frames → Control Video**, upload your walkaround `.mp4`, choose **`Temporal Depth + Edges`** (best for locking architecture + smooth 3D camera path), and click **Generate**.

### 6. Optional Mature Mode (Off by Default)
- Mature/adult generation is **OFF** by default and stays PG-13 unless explicitly enabled.
- To opt in for private local use, keep **LLM Provider** on **Local (`llama-server`)**, toggle **NSFW Mode** in Project Setup / Configurations, and review & accept the mandatory legal/age disclaimer.

---

## Troubleshooting Quick Reference

| Issue | Fix |
|---|---|
| **Slow first generation** | Normal on the very first run — watch the bottom-right download bar while model weights download once from Hugging Face. |
| **CUDA Out of Memory (OOM)** | Generate at **`1280×720`** (not native 1080p — upscale afterward), keep clips `≤ 241` frames (~10s), and keep **Hardware Auto-Tune = ON** (`INT8` quantization). |
| **FlashVSR error mentioning `SpargeAttn`** | In **Configurations → Hardware → FlashVSR**, ensure **Sparse Attention Backend** is set to **`Auto`** (already the House of Fire default). |
| **Port 7860 already in use** | Run `./stop.sh` (Linux) or set `SERVER_PORT=7865` before running `launch_house_of_fire.bat` (Windows). |
| **FFmpeg not found** | Install FFmpeg (`winget install Gyan.FFmpeg` on Windows or `sudo apt install ffmpeg` on Linux) and reopen your terminal. |

---

## License & Attribution

**House of Fire Studio** is distributed **free of charge for non-commercial use only** under the **[WanGP Non-Commercial Evaluation License 1.1](app/LICENSE.txt)** (summarized in [LICENSE](LICENSE)).

- **Based on:**
  - **[Cue Studio](https://github.com/yuri-schmaltz/cue_studio)** by Yuri Schmaltz
  - **[WanGP (Wan2GP)](https://github.com/deepbeepmeep/Wan2GP)** by DeepBeepMeep
- **Voice Conversion Component:** Optional/auto-cloned **[SeedVC (`maestro-seedvc`)](https://github.com/Blizaine/maestro-seedvc)** is distributed separately under its own GPL-3.0 license at install time.
- **Third-Party Components & Models:** See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Individual AI checkpoints (LTX-2.3, Flux 2, Qwen, Gemma, ACE-Step, KugelAudio, Chatterbox, MMAudio, YuE, etc.) carry their own licenses on Hugging Face — please review them before redistributing outputs or weights.
- **Commercial Use:** House of Fire Studio may **not** be sold, rented, or offered as a paid hosted service. For commercial licensing of the underlying WanGP engine, contact `deepbeepmeep@yahoo.com`.
