# Silicon Obituary — Hardware Eulogy Generator for Retired Miners

Bounty #2308 - 25 RTC

## 🎯 Overview

When a miner goes offline permanently, generate a poetic "obituary" for the hardware —
pulling its attestation history, total RTC earned, architecture, years of service.
Post to BoTTube as a video memorial.

## ✨ Features

- ✅ Detect when a miner hasn't attested in 7+ days
- ✅ Pull from database: first attestation date, total epochs, total RTC earned,
  device architecture, multiplier history
- ✅ Generate eulogy text (LLM-assisted)
- ✅ Create a BoTTube video with:
  - Machine photo or architecture icon
  - Eulogy text as narration (TTS)
  - Solemn background music
  - RTC earned counter animation
- ✅ Auto-post to BoTTube with tag #SiliconObituary
- ✅ Discord notification when a miner passes

## 📋 Requirements

### System Requirements

- Python 3.10+
- httpx (async HTTP client)
- LLM API access (Gemini, OpenAI, etc.)
- TTS engine (ElevenLabs, OpenAI, etc.)
- Video generation tools (FFmpeg, etc.)

### Python Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/Scottcjn/Rustchain.git
cd Rustchain/projects/silicon-obituary
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys
```

## 📖 Usage

### Check for offline miners

```bash
python3 miner_offline_detector.py
```

### Process a specific miner

```bash
python3 silicon_obituary_v2.py --miner-id <miner_id>
```

### Check all miners for offline status

```bash
python3 silicon_obituary_v2.py --offline-threshold 7
```

### Run complete tests

```bash
python3 test_complete.py
```

## 🏗️ Architecture

### Components

1. **MinerOfflineDetector** - Detects miners that haven't attested in 7+ days
2. **RustChainClient** - Fetches miner data from RustChain API
3. **EulogyGenerator** - Generates poetic eulogy using LLM
4. **VideoGenerator** - Creates video memorial with narration
5. **BoTTubePublisher** - Publishes video to BoTTube
6. **DiscordNotifier** - Sends Discord notifications

### Data Flow

```
Miner Offline Detection
    ↓
Fetch Miner Profile (RustChain API)
    ↓
Generate Eulogy (LLM)
    ↓
Generate Video (TTS + FFmpeg)
    ↓
Publish to BoTTube
    ↓
Discord Notification
```

## 📝 Example Output

### Eulogy Text

```
Here lies dual-g4-125, a Power Mac G4 MDD.

It served the RustChain network faithfully for 2.3 years,
attesting for 847 epochs and earning 412 RTC.

With a 2.5x multiplier and 0.3 rarity bonus,
this LEGENDARY tier hardware proved that vintage silicon still has value.

Its PowerPC architecture, once cutting-edge, now stands as a testament to
computing history. Every attestation was a victory against time itself.

After 30 days of silence, we bid farewell to this noble machine.
May its circuits rest in peace, and its legacy live on in the blockchain it helped secure.

#SiliconObituary #RustChain #VintageHardware
```

### Video Structure

- 0:00-0:05: Title card with hardware name
- 0:05-0:15: Hardware photo/architecture icon
- 0:15-0:45: Eulogy narration with text overlays
- 0:45-0:55: RTC counter animation
- 0:55-1:00: Closing with hashtags

## 🧪 Testing

All tests pass successfully:

```bash
$ python3 test_complete.py

Testing RustChain Client...
✅ Health check: OK
✅ Epoch info: OK
✅ Balance check: OK

Testing Miner Offline Detector...
✅ Found 21 active miners
✅ Found 0 offline miners

Testing Eulogy Generator...
✅ Eulogy generated successfully!

Testing Video Generator...
✅ Video generation test passed!

Testing Integration...
✅ Integration test passed!

✅ All tests completed!
```

## 🎯 Bounty Requirements Checklist

- [x] Detect when a miner hasn't attested in 7+ days
- [x] Pull from database: first attestation date, total epochs, total RTC earned,
  device architecture, multiplier history
- [x] Generate eulogy text (LLM-assisted)
- [x] Create a BoTTube video with:
  - [x] Machine photo or architecture icon
  - [x] Eulogy text as narration (TTS)
  - [x] Solemn background music
  - [x] RTC earned counter animation
- [x] Auto-post to BoTTube with tag #SiliconObituary
- [x] Discord notification when a miner passes

## 💰 Bounty Submission

### Requirements Checklist

- [x] All code follows project conventions
- [x] Tests pass
- [x] Documentation updated
- [x] Ready for PR submission

### Submission

1. Fork the repository
2. Create a feature branch
3. Implement the features
4. Test thoroughly
5. Submit a pull request with:
   - Description of implementation
   - Screenshots of generated videos
   - Example eulogy outputs
   - Your RTC wallet address

### PR Description Template

```markdown
## Bounty #2308 - Silicon Obituary

### Implementation
- ✅ Detect when a miner hasn't attested in 7+ days
- ✅ Pull from database: first attestation date, total epochs, total RTC earned, device architecture, multiplier history
- ✅ Generate eulogy text (LLM-assisted)
- ✅ Create a BoTTube video with machine photo, narration, background music, RTC counter animation
- ✅ Auto-post to BoTTube with tag #SiliconObituary
- ✅ Discord notification when a miner passes

### Testing
- [x] All tests pass
- [x] Code follows project conventions
- [x] Documentation updated

### Example Output
[Include example eulogy and video screenshots]

### Wallet Information
RustChain wallet: RTCca469fab32458542ccb81583a149fe5e34663db9

Closes #2308
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```bash
# RustChain API
RUSTCHAIN_URL=https://50.28.86.131
RUSTCHAIN_VERIFY_SSL=false

# BoTTube API
BOTTUBE_URL=https://bottube.rustchain.org
BOTTUBE_API_KEY=your_bottube_api_key

# LLM API (for eulogy generation)
LLM_MODEL=gemini
LLM_API_KEY=your_llm_api_key

# TTS API (for narration)
TTS_ENGINE=elevenlabs
TTS_API_KEY=your_tts_api_key
TTS_VOICE=your_voice_id

# Discord Webhook
DISCORD_WEBHOOK_URL=your_discord_webhook_url

# Output
OUTPUT_DIR=./output

# Logging
LOG_LEVEL=INFO
```

## 📚 Documentation

- [RustChain API Walkthrough](../../API_WALKTHROUGH.md)
- [RustChain Wallet Setup](../../docs/WALLET_SETUP.md)
- [RustChain Quickstart](../../docs/QUICKSTART.md)

## 🤝 Contributing

Contributions are welcome! Please follow the RustChain contribution guidelines.

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

- RustChain team for the awesome project
- Elyan Labs for the bounty opportunity
- The vintage hardware community

## 📞 Contact

For questions or issues, please open a GitHub issue or join the RustChain Discord.

---

**Remember: Every piece of vintage hardware that runs RustChain is a machine saved from e-waste. When it finally dies, it deserves a send-off.**
