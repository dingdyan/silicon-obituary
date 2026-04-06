#!/usr/bin/env python3
"""
Test script for Silicon Obituary

This script tests the basic functionality of the Silicon Obituary system.
"""

import asyncio
import json
import sys
from datetime import datetime, timezone, timedelta

# Add parent directory to path
sys.path.insert(0, ".")

from silicon_obituary import (
    EulogyGenerator,
    MinerProfile,
    RustChainClient,
    VideoGenerator,
)


async def test_rustchain_client():
    """Test RustChain API client."""
    print("Testing RustChain Client...")
    print("=" * 60)

    client = RustChainClient()

    try:
        # Test health endpoint
        health = await client.get_health()
        print(f"✅ Health check: {json.dumps(health, indent=2)}")

        # Test epoch endpoint
        epoch = await client.get_epoch()
        print(f"✅ Epoch info: {json.dumps(epoch, indent=2)}")

    except Exception as e:
        print(f"❌ Error: {e}")

    finally:
        await client.close()

    print()


async def test_eulogy_generator():
    """Test eulogy generation."""
    print("Testing Eulogy Generator...")
    print("=" * 60)

    # Create a test miner profile
    profile = MinerProfile(
        miner_id="test-miner-123",
        hardware_name="Power Mac G4 MDD",
        architecture="PowerPC 7455",
        family="PowerPC",
        year=2002,
        first_attestation_date="2023-01-15",
        last_attestation_date="2024-03-01",
        total_epochs=847,
        total_rtc_earned=412.5,
        current_balance=412.5,
        multiplier=2.5,
        rarity_bonus=0.3,
        tier="LEGENDARY",
        years_of_service=1.2,
        days_offline=30,
    )

    generator = EulogyGenerator()

    try:
        eulogy = await generator.generate(profile)
        print(f"✅ Eulogy generated successfully!")
        print(f"\nTitle: {eulogy.title}")
        print(f"\nBody:\n{eulogy.body}")
        print(f"\nHashtags: {', '.join(eulogy.hashtags)}")

    except Exception as e:
        print(f"❌ Error: {e}")

    print()


async def test_video_generator():
    """Test video generation."""
    print("Testing Video Generator...")
    print("=" * 60)

    generator = VideoGenerator(output_dir="./test_output")

    # Create test data
    profile = MinerProfile(
        miner_id="test-miner-123",
        hardware_name="Power Mac G4 MDD",
        architecture="PowerPC 7455",
        family="PowerPC",
        year=2002,
        first_attestation_date="2023-01-15",
        last_attestation_date="2024-03-01",
        total_epochs=847,
        total_rtc_earned=412.5,
        current_balance=412.5,
        multiplier=2.5,
        rarity_bonus=0.3,
        tier="LEGENDARY",
        years_of_service=1.2,
        days_offline=30,
    )

    eulogy_content = type("EulogyContent", (), {
        "title": "Rest in Peace: Power Mac G4 MDD",
        "body": "Test eulogy body...",
        "hashtags": ["#SiliconObituary"],
    })()

    try:
        video_path = await generator.generate(profile, eulogy_content)
        print(f"✅ Video generation test passed!")
        print(f"   Video would be saved to: {video_path}")

    except Exception as e:
        print(f"❌ Error: {e}")

    print()


async def test_miner_profile():
    """Test miner profile creation."""
    print("Testing Miner Profile...")
    print("=" * 60)

    profile = MinerProfile(
        miner_id="test-miner-123",
        hardware_name="Power Mac G4 MDD",
        architecture="PowerPC 7455",
        family="PowerPC",
        year=2002,
        first_attestation_date="2023-01-15",
        last_attestation_date="2024-03-01",
        total_epochs=847,
        total_rtc_earned=412.5,
        current_balance=412.5,
        multiplier=2.5,
        rarity_bonus=0.3,
        tier="LEGENDARY",
        years_of_service=1.2,
        days_offline=30,
    )

    print(f"✅ Miner profile created successfully!")
    print(f"\nMiner ID: {profile.miner_id}")
    print(f"Hardware: {profile.hardware_name}")
    print(f"Architecture: {profile.architecture}")
    print(f"Total Epochs: {profile.total_epochs}")
    print(f"Total RTC: {profile.total_rtc_earned:.2f}")
    print(f"Years of Service: {profile.years_of_service:.1f}")
    print(f"Days Offline: {profile.days_offline}")

    print()


async def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("Silicon Obituary Test Suite")
    print("=" * 60)
    print()

    # Run tests
    await test_miner_profile()
    await test_eulogy_generator()
    await test_video_generator()
    await test_rustchain_client()

    print("=" * 60)
    print("✅ All tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
