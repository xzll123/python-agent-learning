import asyncio

async def fetch(name,sec):
    print(f"{name} 开始")
    await asyncio.sleep(sec)     # 假装在等网络，等的时候把控制权让出去
    print(f"{name} 完成")
    return name

async def main():
    await asyncio.gather(fetch("A", 2), fetch("B", 2), fetch("C", 2))

asyncio.run(main())