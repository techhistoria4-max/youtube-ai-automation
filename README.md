# YouTube AI Automation Starter

This is a zero-subscription starter project for a scheduled YouTube workflow.
It is a **starter**, not a one-click finished automation: API credentials and OAuth
authorization must be configured by the channel owner.

## What it is designed to do
1. Run on a schedule using GitHub Actions.
2. Generate a topic/script using an AI API (adapter placeholder).
3. Produce narration locally with Piper (must be installed in the runner).
4. Assemble a video with FFmpeg from properly licensed assets.
5. Upload through the YouTube Data API after OAuth is configured.

## Important free-tier limitations
- GitHub Actions has usage limits; scheduled runs are not guaranteed to start at an exact minute.
- Free AI API quotas and availability can change.
- Hosted runners are temporary. Large video renders and asset downloads may exceed time/storage limits.
- YouTube API upload can require project verification/audit in some circumstances. New API projects may have uploads restricted to private until compliance is completed.
- Do not put passwords, OTPs, OAuth tokens, or API keys in source code.

## First safe milestone
Run `python src/healthcheck.py` locally. Then configure GitHub repository secrets.
Do not enable public auto-publishing until you have reviewed several test videos.

## Required secrets (only after you create/configure the services)
- `GEMINI_API_KEY`
- `YOUTUBE_CLIENT_ID`
- `YOUTUBE_CLIENT_SECRET`
- `YOUTUBE_REFRESH_TOKEN` (generated through Google's OAuth consent flow)
- `PEXELS_API_KEY` (optional)

Never share these values in chat. Add them in GitHub:
Repository → Settings → Secrets and variables → Actions → New repository secret.

## Workflow
The included workflow runs manually and on a weekly schedule. It currently runs a
health check only. The production pipeline should be enabled in stages after
credentials, licensed assets, and video quality checks are validated.
