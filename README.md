# 壁厚复测台

换班时由写环器给两路探头制作实体环。装环后，测量台接入的是取样器读到的一圈，不附带制环工单。零偏单位与探头原整数读数相同。

## 现场接口

`programmer.write_ring(a, b)` 返回装夹用的环。`ring.reflectance(i)` 给出写入坐标第 i 格的黑白值，坐标为 0 至 47。物理环的取样接口只包含这48格。每班重写，实写图样可随写读系统一起修订。

`transmitter.ScanRecord(ring, start, direction, flips)` 记录实写与实读图像，分别可从 `written` 和 `observed` 取六个字节。`start` 是第一格的写入坐标，`direction` 取 1 或 −1。`flips` 按本次读出顺序从零计数。`packet()` 返回送读头的整件。头两字节为 ASCII R1，第三字节为格数，第四字节保留为零。线路图像首格占首个载荷字节的最高位。

`head.Head(publish)` 可连续办理多件。每件调用 `begin((raw_a, raw_b))`，任意次 `feed(bytes_like)`，最后 `end()` 领取回执。`feed` 返回 None。成功回执的 `status` 为 `OK`，`zero`、`corrected` 各为甲乙有序二元组，接收方 `publish` 收到该校正二元组一次。坏线路件返回 `BAD_FRAME`，读到必须拒读的环返回 `BAD_RING`。两种拒绝回执的 `zero` 和 `corrected` 都是 None，发布次数为零。

`bench.Bench(publish).measure(zero, raw, start=0, direction=1, flips=(), widths=())` 可在台上跑一次完整交接，返回扫描记录和回执。`widths` 依次指定分片长度，剩余部分在末片送完。业务读头也可独立接收取样器以外的录制报文。

## 运行

从根目录运行 `python3 -B incident.py` 可读取换班事故的实写图像、实读图像、校正回执及实际发布记录。`python3 -B demo.py` 让同一个读头先接一件截短报文，再接一个双格翻读环，随后复核完整好环。

`python3 -B verify.py` 汇总原测试、事故复核及单通道额定负载的退出结果。`python3 -B rating.py` 的外部夹具逐件改变起点、读向和一处翻读，核对全部4096对零偏。另一台只接收线路报文的读头按相反的办理顺序独立复核。混合写读通道在新解释器内预载计量脚本用到的标准库，随后开启 tracemalloc 并加载业务模块。输入、发布和通道内办理暂存计入峰值，夹具在通道外保管读姿、期望值和已取走的结果。输出单位为字节。

根目录运行清单采用第1版 cli 约定。setup 是准备命令的参数数组列表，verify 和 demo 各为可直接执行的参数数组。本台无额外安装步骤。
