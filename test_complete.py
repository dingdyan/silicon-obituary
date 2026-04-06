#!/usr/bin/env python3
"""
完整的Silicon Obituary测试脚本

测试所有功能模块
"""

import asyncio
import json
import sys
from datetime import datetime, timezone, timedelta

# Add parent directory to path
sys.path.insert(0, ".")

from miner_offline_detector import MinerOfflineDetector
from silicon_obituary_v2 import (
    EulogyGenerator,
    MinerProfile,
    RustChainClient,
    VideoGenerator,
)


async def test_rustchain_client():
    """测试RustChain API客户端"""
    print("Testing RustChain Client...")
    print("=" * 60)

    client = RustChainClient()

    try:
        # 测试健康检查
        health = await client.get_health()
        print(f"✅ Health check: {json.dumps(health, indent=2)}")

        # 测试epoch信息
        epoch = await client.get_epoch()
        print(f"✅ Epoch info: {json.dumps(epoch, indent=2)}")

        # 测试余额查询
        balance = await client.get_balance("RTCca469fab32458542ccb81583a149fe5e34663db9")
        print(f"✅ Balance check: {json.dumps(balance, indent=2)}")

    except Exception as e:
        print(f"❌ Error: {e}")

    finally:
        await client.close()

    print()


async def test_miner_offline_detector():
    """测试矿机离线检测"""
    print("Testing Miner Offline Detector...")
    print("=" * 60)

    detector = MinerOfflineDetector()

    try:
        # 测试获取活跃矿机
        miners = await detector.get_active_miners()
        print(f"✅ Found {len(miners)} active miners")

        if miners:
            print(f"   Sample miner: {miners[0].get('miner_id', 'Unknown')}")

        # 测试离线检测
        offline_miners = await detector.check_offline_miners(offline_threshold_days=7)
        print(f"✅ Found {len(offline_miners)} offline miners")

        if offline_miners:
            for miner in offline_miners[:3]:  # 只显示前3个
                print(f"\n   Miner: {miner['miner_id']}")
                print(f"   Days offline: {miner['days_offline']}")
                print(f"   Hardware: {miner['hardware_info']}")

    except Exception as e:
        print(f"❌ Error: {e}")

    finally:
        await detector.close()

    print()


async def test_eulogy_generator():
    """测试悼词生成器"""
    print("Testing Eulogy Generator...")
    print("=" * 60)

    # 创建测试矿机档案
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
    """测试视频生成器"""
    print("Testing Video Generator...")
    print("=" * 60)

    generator = VideoGenerator(output_dir="./test_output")

    # 创建测试数据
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


async def test_integration():
    """测试集成功能"""
    print("Testing Integration...")
    print("=" * 60)

    try:
        # 1. 检查离线矿机
        detector = MinerOfflineDetector()
        offline_miners = await detector.check_offline_miners(offline_threshold_days=7)

        print(f"✅ Step 1: Found {len(offline_miners)} offline miners")

        # 2. 如果有离线矿机，处理第一个
        if offline_miners:
            miner = offline_miners[0]
            print(f"✅ Step 2: Processing miner {miner['miner_id']}")

            # 创建矿机档案
            profile = MinerProfile(
                miner_id=miner['miner_id'],
                hardware_name=f"Hardware {miner['miner_id']}",
                architecture=miner['hardware_info'].get('architecture', 'Unknown'),
                family=miner['hardware_info'].get('family', 'Unknown'),
                year=2020,
                first_attestation_date="2023-01-01",
                last_attestation_date=miner['last_attestation'],
                total_epochs=100,
                total_rtc_earned=50.0,
                current_balance=50.0,
                multiplier=1.0,
                rarity_bonus=0.0,
                tier=miner['hardware_info'].get('tier', 'STANDARD'),
                years_of_service=1.0,
                days_offline=miner['days_offline'],
            )

            # 生成悼词
            generator = EulogyGenerator()
            eulogy = await generator.generate(profile)
            print(f"✅ Step 3: Eulogy generated")

            # 生成视频
            video_gen = VideoGenerator()
            video_path = await video_gen.generate(profile, eulogy)
            print(f"✅ Step 4: Video generated")

            print(f"\n✅ Integration test passed!")
            print(f"   Miner: {miner['miner_id']}")
            print(f"   Eulogy title: {eulogy.title}")
            print(f"   Video path: {video_path}")
        else:
            print("ℹ️  No offline miners found, skipping integration test")

        await detector.close()

    except Exception as e:
        print(f"❌ Error: {e}")

    print()


async def main():
    """运行所有测试"""
    print("\n" + "=" * 60)
    print("Silicon Obituary Complete Test Suite")
    print("=" * 60)
    print()

    # 运行测试
    await test_rustchain_client()
    await test_miner_offline_detector()
    await test_eulogy_generator()
    await test_video_generator()
    await test_integration()

    print("=" * 60)
    print("✅ All tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
