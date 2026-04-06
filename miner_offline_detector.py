#!/usr/bin/env python3
"""
矿机离线检测模块

检测哪些矿机已经7天没有进行attestation
"""

import asyncio
import logging
from datetime import datetime, timezone, timedelta
from typing import List, Dict, Any, Optional

import httpx

logger = logging.getLogger(__name__)


class MinerOfflineDetector:
    """检测离线矿机的类"""

    def __init__(self, rustchain_url: str = "https://50.28.86.131", verify_ssl: bool = False):
        self.rustchain_url = rustchain_url
        self.verify_ssl = verify_ssl
        self._client = httpx.AsyncClient(
            timeout=httpx.Timeout(30.0),
            verify=verify_ssl,
            headers={"User-Agent": "silicon-obituary/1.0"},
        )

    async def close(self):
        """关闭HTTP客户端"""
        await self._client.aclose()

    async def get_active_miners(self) -> List[Dict[str, Any]]:
        """获取当前活跃的矿机列表"""
        try:
            response = await self._client.get(f"{self.rustchain_url}/api/miners")
            response.raise_for_status()
            data = response.json()

            # 返回矿机列表
            if isinstance(data, list):
                return data
            elif isinstance(data, dict) and "miners" in data:
                return data["miners"]
            else:
                logger.warning(f"Unexpected response format: {type(data)}")
                return []

        except Exception as e:
            logger.error(f"Failed to get active miners: {e}")
            return []

    async def get_miner_last_attestation(self, miner_id: str) -> Optional[datetime]:
        """获取矿机最后一次attestation的时间"""
        try:
            # 这里需要调用RustChain API获取矿机详细信息
            # 目前RustChain API可能没有这个端点，我们需要实现或使用其他方法

            # 临时方案：从活跃矿机列表中获取
            miners = await self.get_active_miners()
            for miner in miners:
                if miner.get("miner_id") == miner_id:
                    last_seen = miner.get("last_seen")
                    if last_seen:
                        # 尝试解析时间戳
                        try:
                            if isinstance(last_seen, (int, float)):
                                return datetime.fromtimestamp(last_seen, tz=timezone.utc)
                            elif isinstance(last_seen, str):
                                return datetime.fromisoformat(last_seen.replace("Z", "+00:00"))
                        except Exception as e:
                            logger.warning(f"Failed to parse last_seen for {miner_id}: {e}")
                    break

            return None

        except Exception as e:
            logger.error(f"Failed to get miner last attestation: {e}")
            return None

    async def check_offline_miners(
        self,
        offline_threshold_days: int = 7
    ) -> List[Dict[str, Any]]:
        """检查离线矿机

        Args:
            offline_threshold_days: 离线阈值天数

        Returns:
            离线矿机列表，每个矿机包含：
            - miner_id: 矿机ID
            - last_attestation: 最后一次attestation时间
            - days_offline: 离线天数
            - hardware_info: 硬件信息（如果有）
        """
        logger.info(f"Checking for miners offline for {offline_threshold_days}+ days")

        # 获取所有活跃矿机
        active_miners = await self.get_active_miners()
        logger.info(f"Found {len(active_miners)} active miners")

        # 检查每个矿机的最后attestation时间
        offline_miners = []
        threshold = timedelta(days=offline_threshold_days)
        now = datetime.now(timezone.utc)

        for miner in active_miners:
            miner_id = miner.get("miner_id")
            if not miner_id:
                continue

            # 获取最后一次attestation时间
            last_attestation = await self.get_miner_last_attestation(miner_id)

            if last_attestation:
                # 计算离线天数
                time_since_last = now - last_attestation
                days_offline = time_since_last.total_seconds() / 86400

                # 如果超过阈值，添加到离线列表
                if days_offline >= offline_threshold_days:
                    offline_miners.append({
                        "miner_id": miner_id,
                        "last_attestation": last_attestation.isoformat(),
                        "days_offline": int(days_offline),
                        "hardware_info": {
                            "architecture": miner.get("architecture", "Unknown"),
                            "family": miner.get("family", "Unknown"),
                            "tier": miner.get("tier", "Unknown"),
                        }
                    })

        logger.info(f"Found {len(offline_miners)} miners offline for {offline_threshold_days}+ days")

        return offline_miners

    async def get_miner_balance(self, miner_id: str) -> Optional[float]:
        """获取矿机余额"""
        try:
            response = await self._client.get(
                f"{self.rustchain_url}/wallet/balance",
                params={"miner_id": miner_id}
            )
            response.raise_for_status()
            data = response.json()
            return data.get("amount_rtc", 0.0)

        except Exception as e:
            logger.error(f"Failed to get miner balance: {e}")
            return None


async def main():
    """测试离线检测功能"""
    logging.basicConfig(level=logging.INFO)

    detector = MinerOfflineDetector()

    try:
        # 检查离线矿机
        offline_miners = await detector.check_offline_miners(offline_threshold_days=7)

        print(f"\nFound {len(offline_miners)} offline miners:")
        print("=" * 60)

        for miner in offline_miners:
            print(f"\nMiner ID: {miner['miner_id']}")
            print(f"Last Attestation: {miner['last_attestation']}")
            print(f"Days Offline: {miner['days_offline']}")
            print(f"Hardware: {miner['hardware_info']}")

            # 获取余额
            balance = await detector.get_miner_balance(miner['miner_id'])
            if balance is not None:
                print(f"Balance: {balance:.2f} RTC")

    finally:
        await detector.close()


if __name__ == "__main__":
    asyncio.run(main())
