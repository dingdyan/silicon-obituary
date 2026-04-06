#!/usr/bin/env python3
"""
Enhanced Eulogy Generator with LLM integration

Supports multiple LLM providers:
- Gemini (default)
- OpenAI
- Anthropic
"""

import asyncio
import json
import logging
import os
from typing import Optional

import httpx

logger = logging.getLogger(__name__)


class EnhancedEulogyGenerator:
    """Enhanced eulogy generator with LLM integration."""

    def __init__(self, model: str = "gemini", api_key: Optional[str] = None):
        self.model = model
        self.api_key = api_key or os.getenv("LLM_API_KEY")
        self._client = httpx.AsyncClient(timeout=60.0)

    async def close(self):
        """Close the HTTP client."""
        await self._client.aclose()

    async def generate(self, profile) -> type("EulogyContent"):
        """Generate eulogy using LLM."""
        logger.info(f"Generating eulogy for miner: {profile.miner_id}")

        # Build prompt
        prompt = self._build_prompt(profile)

        try:
            # Generate eulogy using LLM
            if self.model == "gemini":
                eulogy_text = await self._generate_with_gemini(prompt)
            elif self.model == "openai":
                eulogy_text = await self._generate_with_openai(prompt)
            elif self.model == "anthropic":
                eulogy_text = await self._generate_with_anthropic(prompt)
            else:
                # Fallback to template
                eulogy_text = self._generate_template_eulogy(profile)

            # Parse response
            title, body, hashtags = self._parse_eulogy_response(eulogy_text)

            # Create EulogyContent object
            EulogyContent = type("EulogyContent", (), {
                "title": title,
                "body": body,
                "hashtags": hashtags,
                "generated_at": "",
                "miner_id": profile.miner_id,
            })

            return EulogyContent()

        except Exception as e:
            logger.error(f"Failed to generate eulogy with LLM: {e}")
            logger.info("Falling back to template-based generation")

            # Fallback to template
            return self._generate_template_eulogy(profile)

    def _build_prompt(self, profile) -> str:
        """Build LLM prompt from miner profile."""
        prompt = f"""Generate a poetic eulogy for a retired RustChain miner.

Hardware Details:
- Name: {profile.hardware_name}
- Architecture: {profile.architecture}
- Family: {profile.family}
- Year: {profile.year}
- Tier: {profile.tier}

Mining Statistics:
- First attestation: {profile.first_attestation_date}
- Last attestation: {profile.last_attestation_date}
- Total epochs: {profile.total_epochs}
- Total RTC earned: {profile.total_rtc_earned:.2f}
- Current balance: {profile.current_balance:.2f}
- Multiplier: {profile.multiplier}x
- Rarity bonus: {profile.rarity_bonus}

Service:
- Years of service: {profile.years_of_service:.1f}
- Days offline: {profile.days_offline}

Requirements:
1. Write a poetic, respectful eulogy (200-300 words)
2. Include all the real data above
3. Be solemn but celebratory of the hardware's service
4. Mention the hardware's unique characteristics
5. End with a tribute to its contribution to RustChain
6. Include the hashtag #SiliconObituary

Example style:
"Here lies dual-g4-125, a Power Mac G4 MDD. It attested for 847 epochs and earned 412 RTC.
Its cache timing fingerprint was as unique as a snowflake in a blizzard of modern silicon.
It is survived by its power supply, which still works."

Please respond in the following format:
TITLE: [eulogy title]
BODY: [eulogy body]
HASHTAGS: [comma-separated hashtags]
"""
        return prompt

    async def _generate_with_gemini(self, prompt: str) -> str:
        """Generate eulogy using Gemini API."""
        if not self.api_key:
            raise ValueError("Gemini API key not provided")

        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={self.api_key}"

        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ]
        }

        response = await self._client.post(url, json=payload)
        response.raise_for_status()

        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]

    async def _generate_with_openai(self, prompt: str) -> str:
        """Generate eulogy using OpenAI API."""
        if not self.api_key:
            raise ValueError("OpenAI API key not provided")

        url = "https://api.openai.com/v1/chat/completions"

        payload = {
            "model": "gpt-4",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
        }

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        response = await self._client.post(url, json=payload, headers=headers)
        response.raise_for_status()

        data = response.json()
        return data["choices"][0]["message"]["content"]

    async def _generate_with_anthropic(self, prompt: str) -> str:
        """Generate eulogy using Anthropic API."""
        if not self.api_key:
            raise ValueError("Anthropic API key not provided")

        url = "https://api.anthropic.com/v1/messages"

        payload = {
            "model": "claude-3-opus-20240229",
            "max_tokens": 1000,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }

        response = await self._client.post(url, json=payload, headers=headers)
        response.raise_for_status()

        data = response.json()
        return data["content"][0]["text"]

    def _parse_eulogy_response(self, response: str) -> tuple:
        """Parse LLM response into title, body, and hashtags."""
        title = "Rest in Peace"
        body = response
        hashtags = ["#SiliconObituary", "#RustChain", "#VintageHardware"]

        # Try to parse structured response
        lines = response.split("\n")
        for line in lines:
            if line.startswith("TITLE:"):
                title = line.replace("TITLE:", "").strip()
            elif line.startswith("BODY:"):
                body = line.replace("BODY:", "").strip()
            elif line.startswith("HASHTAGS:"):
                hashtags_str = line.replace("HASHTAGS:", "").strip()
                hashtags = [tag.strip() for tag in hashtags_str.split(",")]

        return title, body, hashtags

    def _generate_template_eulogy(self, profile) -> type("EulogyContent"):
        """Generate template-based eulogy (fallback)."""
        eulogy = f"""Here lies {profile.hardware_name}, a {profile.architecture} from {profile.year}.

It served the RustChain network faithfully for {profile.years_of_service:.1f} years,
attesting for {profile.total_epochs} epochs and earning {profile.total_rtc_earned:.2f} RTC.

With a {profile.multiplier}x multiplier and {profile.rarity_bonus} rarity bonus,
this {profile.tier} tier hardware proved that vintage silicon still has value.

Its {profile.family} architecture, once cutting-edge, now stands as a testament to
computing history. Every attestation was a victory against time itself.

After {profile.days_offline} days of silence, we bid farewell to this noble machine.
May its circuits rest in peace, and its legacy live on in the blockchain it helped secure.

#SiliconObituary #RustChain #VintageHardware
"""

        EulogyContent = type("EulogyContent", (), {
            "title": f"Rest in Peace: {profile.hardware_name}",
            "body": eulogy,
            "hashtags": ["#SiliconObituary", "#RustChain", "#VintageHardware"],
            "generated_at": "",
            "miner_id": profile.miner_id,
        })

        return EulogyContent()
