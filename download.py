import requests
import os
import time
from typing import List, Optional

# -------------------------- 配置区域（新增重试次数+失败记录路径） --------------------------
# 1. 仓库列表（保持不变，已含 /final-project）
REPO_LIST: List[str] = [
    "chaijiayou/final-project",
    "saltycatcbw/final-project",
    "yeahteddy/final-project",
    "cwy-2025/final-project",
    "docker_ck/final-project",
    "magic-2025/final-project",
    "dingchanglei/docker-exercises/final-project",
    "dingchanglei/final-project",
    "dwj_xjtu/final-project",
    "fzx2005/final-project",
    "mmu.lqe/final-project",
    "guoyuanlin/final-project",
    "mrhanjiye/final-project",
    "fendyuu/final-project",
    "zuoyehzh/final-project",
    "tryhmh/final-project",
    "hjj-2025/final-project",
    "test-20/final-project",
    "xjtu-tencent-docker/final-project",
    "hhhxs_2509/final-project",
    "shiyuan114514/final-project",
    "blueberry_123/final-project",
    "liwenzhao/final-project",
    "lixinyang123/final-project",
    "lpdrqtl/final-project",
    "lyc-2025/final-project",
    "lizhaoyan-2025/final-project",
    "lcxxx-2025/final-project",
    "xjtulyb/final-project",
    "hfk-2025/final-project",
    "XJTUlcz/final-project",
    "yslcCode/final-project",
    "lchzhl/final-project",
    "liuyihang/final-project",
    "ziyuliu258/final-project",
    "llx-2025/final-project",
    "solitudinis/final-project",
    "u/cnb.bMliXrVjwHA/final-project",
    "wslj-2025/final-project",
    "ldc111/final-project",
    "mhq2049/final-project",
    "yoyomeng/final-project",
    "pqb_hood/final-project",
    "puzhaoyu/final-project",
    "ztmy_acane/final-project",
    "rao-2025/final-project",
    "sqhcnbresources/final-project",
    "sdongfangshengs/final-project",
    "slky-2025/final-project",
    "warrior_0816/final-project",
    "tjy-104/final-project",
    "bMVeRjwmhPA/final-project",
    "wangbingxiang/final-project",
    "wanghy/final-project",
    "wangmywyt/final-project",
    "vibrancy05/final-project",
    "whb123_123/final-project",
    "wuhaotong/final-project",
    "xjtu-jsj2303-wdz/final-project",
    "wujuntao/final-project",
    "wmopensource/final-project",
    "wuwen_2004/final-project",
    "xjtuxxz/xjtuxxz/final-project",
    "xjh.da/docker-exercises/final-project",
    "ycyyx_0504/final-project",
    "yangmingyu-2025/final-project",
    "nunotaba/final-project",
    "yuaiying1282399249/final-project",
    "yuhuahong0602/final-project",
    "yuxiao666/final-project",
    "zhangjietao/final-project",
    "zaoshuye/final-project",
    "zsyms/final-project",
    "tryzwy/final-project",
    "sonder_338/final-project",
    "remin-2025/final-project",
    "nimeishuli/final-project",
    "bMFeN7jGgPA/final-project",
    "xjtu-zyz/final-project"
]

# 2. 待下载文件列表（不变）
FILE_NAMES: List[str] = [
    "backend/Dockerfile",
    "frontend/Dockerfile",
    "docker-compose.yml"
]

# 3. URL 模板（不变）
BASE_URL_TEMPLATE: str = "https://cnb.cool/{repo}/-/git/raw/main/{filename}?download=true"

# 4. 本地目录配置
SAVE_ROOT_DIR: str = os.path.join(os.path.dirname(__file__), "cnb_downloads")
FAILED_TASKS_FILE: str = os.path.join(SAVE_ROOT_DIR, "failed_tasks.txt")  # 失败任务记录文件
DOWNLOAD_LOG_FILE: str = os.path.join(SAVE_ROOT_DIR, "download_log.txt")  # 完整下载日志

# 5. 请求与重试配置（新增：可调整重试次数）
REQUEST_TIMEOUT: int = 20  # 超时时间（秒）
MAX_RETRIES: int = 3       # 单个文件最大重试次数（从2调整为3，可按需修改）
REQUEST_DELAY: float = 1.5 # 每次请求间隔（秒），避免请求过快
# --------------------------------------------------------------


def init_env() -> None:
    """初始化环境：创建保存目录、失败任务文件（若不存在）"""
    # 创建根保存目录
    if not os.path.exists(SAVE_ROOT_DIR):
        os.makedirs(SAVE_ROOT_DIR)
        log_message(f"✅ 已创建根保存目录：{SAVE_ROOT_DIR}")
    
    # 创建失败任务文件（若不存在）
    if not os.path.exists(FAILED_TASKS_FILE):
        with open(FAILED_TASKS_FILE, "w", encoding="utf-8") as f:
            f.write("# 失败任务记录格式：仓库名|文件名\n")  # 写入格式说明
        log_message(f"✅ 已创建失败任务记录文件：{FAILED_TASKS_FILE}")
    
    log_message("")


def log_message(msg: str) -> None:
    """同时打印消息到控制台和日志文件"""
    print(msg)
    with open(DOWNLOAD_LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}\n")


def get_file_save_path(repo: str, filename: str) -> str:
    """生成本地文件保存路径"""
    repo_save_dir = os.path.join(SAVE_ROOT_DIR, repo, os.path.dirname(filename))
    if not os.path.exists(repo_save_dir):
        os.makedirs(repo_save_dir, exist_ok=True)
    return os.path.join(repo_save_dir, os.path.basename(filename))


def validate_url(repo: str, filename: str) -> str:
    """验证并返回完整下载URL"""
    download_url = BASE_URL_TEMPLATE.format(repo=repo, filename=filename)
    if "/final-project" not in download_url:
        raise ValueError(f"URL 缺失 /final-project：{download_url}（仓库：{repo}）")
    return download_url


def load_failed_tasks() -> List[tuple]:
    """加载上次失败的任务列表，返回 (仓库名, 文件名) 元组列表"""
    if not os.path.exists(FAILED_TASKS_FILE):
        return []
    
    failed_tasks = []
    with open(FAILED_TASKS_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
        for line in lines:
            line = line.strip()
            # 跳过注释行和空行
            if not line or line.startswith("#"):
                continue
            # 按 "|" 分割仓库名和文件名（格式：仓库名|文件名）
            if "|" in line:
                repo, filename = line.split("|", 1)
                failed_tasks.append((repo.strip(), filename.strip()))
    
    log_message(f"📊 从 {FAILED_TASKS_FILE} 加载到 {len(failed_tasks)} 个失败任务")
    return failed_tasks


def save_failed_task(repo: str, filename: str) -> None:
    """将单个失败任务追加到失败任务文件"""
    # 先检查任务是否已存在（避免重复记录）
    existing_tasks = load_failed_tasks()
    if (repo, filename) not in existing_tasks:
        with open(FAILED_TASKS_FILE, "a", encoding="utf-8") as f:
            f.write(f"{repo}|{filename}\n")
        log_message(f"❌ 已记录失败任务：{repo} -> {filename}")


def clear_failed_tasks() -> None:
    """清空失败任务文件（仅保留格式说明）"""
    with open(FAILED_TASKS_FILE, "w", encoding="utf-8") as f:
        f.write("# 失败任务记录格式：仓库名|文件名\n")
    log_message(f"✅ 已清空失败任务记录")


def is_file_downloaded(repo: str, filename: str) -> bool:
    """检查文件是否已成功下载（通过本地文件是否存在且大小>0判断）"""
    save_path = get_file_save_path(repo, filename)
    if os.path.exists(save_path) and os.path.getsize(save_path) > 0:
        log_message(f"ℹ️ 文件已存在（跳过）：{repo} -> {filename}（路径：{save_path}）")
        return True
    return False


def download_single_file(repo: str, filename: str) -> bool:
    """下载单个文件，返回是否成功"""
    # 先检查文件是否已下载（避免重复下载）
    if is_file_downloaded(repo, filename):
        return True
    
    try:
        download_url = validate_url(repo, filename)
        save_path = get_file_save_path(repo, filename)
        log_message(f"📥 开始下载：{repo} -> {filename}（URL：{download_url}）")
        
        # 多次重试下载
        for retry in range(MAX_RETRIES + 1):
            try:
                # 模拟浏览器请求头
                headers = {
                    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
                    "Accept-Language": "zh-CN,zh;q=0.8,en-US;q=0.5,en;q=0.3",
                    "Referer": f"https://cnb.cool/{repo}/",
                    "Connection": "keep-alive"
                }
                
                # 发送请求
                response = requests.get(
                    url=download_url,
                    timeout=REQUEST_TIMEOUT,
                    stream=True,
                    headers=headers
                )
                response.raise_for_status()  # 4xx/5xx 抛异常
                
                # 分块写入文件
                with open(save_path, "wb") as f:
                    total_size = int(response.headers.get("Content-Length", 0))
                    downloaded_size = 0
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
                            downloaded_size += len(chunk)
                            # 打印下载进度（可选）
                            progress = (downloaded_size / total_size) * 100 if total_size > 0 else 100
                            log_message(f"📊 下载进度：{progress:.1f}%（{downloaded_size}/{total_size} 字节）")
                
                # 验证文件是否下载完整
                if os.path.getsize(save_path) == total_size or total_size == 0:
                    log_message(f"✅ 下载成功：{repo} -> {filename}（保存路径：{save_path}）")
                    time.sleep(REQUEST_DELAY)  # 间隔一段时间再下一个
                    return True
                else:
                    raise Exception(f"文件大小不匹配（本地：{os.path.getsize(save_path)} 字节，服务器：{total_size} 字节）")
            
            except Exception as e:
                error_msg = str(e)
                if retry < MAX_RETRIES:
                    log_message(f"❌ 第 {retry+1}/{MAX_RETRIES} 次失败：{error_msg}，{REQUEST_DELAY} 秒后重试...")
                    time.sleep(REQUEST_DELAY)
                else:
                    log_message(f"❌ 已达最大重试次数（{MAX_RETRIES} 次），下载失败：{error_msg}")
                    save_failed_task(repo, filename)  # 记录失败任务
                    time.sleep(REQUEST_DELAY)
                    return False
    
    except ValueError as e:
        log_message(f"❌ URL 验证失败：{e}")
        save_failed_task(repo, filename)
        time.sleep(REQUEST_DELAY)
        return False


def select_download_mode() -> str:
    """让用户选择下载模式：全量下载 / 仅下载失败任务"""
    while True:
        log_message("请选择下载模式：")
        log_message("1. 全量下载（所有仓库的所有文件，已下载的跳过）")
        log_message("2. 仅下载上次失败的任务（从 failed_tasks.txt 加载）")
        choice = input("输入 1 或 2 并回车：").strip()
        if choice in ["1", "2"]:
            log_message(f"\n✅ 已选择模式：{'全量下载' if choice == '1' else '仅下载失败任务'}\n")
            return choice
        log_message("❌ 输入错误，请重新选择！\n")


def batch_download(mode: str) -> None:
    """批量下载主逻辑：根据模式选择任务列表"""
    # 1. 确定要处理的任务列表
    if mode == "1":
        # 全量模式：生成所有 (仓库, 文件) 任务
        tasks = [(repo, filename) for repo in REPO_LIST for filename in FILE_NAMES]
    else:
        # 失败任务模式：加载上次失败的任务
        tasks = load_failed_tasks()
        if not tasks:
            log_message("ℹ️ 没有找到上次失败的任务，退出程序")
            return
    
    log_message(f"📋 本次共需处理 {len(tasks)} 个任务")
    log_message("=" * 80 + "\n")
    
    # 2. 处理所有任务
    success_count = 0
    failed_count = 0
    
    for idx, (repo, filename) in enumerate(tasks, 1):
        log_message(f"📌 正在处理任务 {idx}/{len(tasks)}：{repo} -> {filename}")
        log_message("-" * 60)
        
        if download_single_file(repo, filename):
            success_count += 1
        else:
            failed_count += 1
        
        log_message("-" * 60 + "\n")
    
    # 3. 处理完成：输出统计结果 + 清空失败任务（若全量模式且无失败）
    log_message("=" * 80)
    log_message(f"📊 下载任务完成！")
    log_message(f"总任务数：{len(tasks)} | 成功：{success_count} | 失败：{failed_count}")
    
    # 若全量模式且无失败，清空失败任务记录
    if mode == "1" and failed_count == 0:
        clear_failed_tasks()
    
    log_message(f"📄 完整日志已保存至：{DOWNLOAD_LOG_FILE}")
    if failed_count > 0:
        log_message(f"❌ 失败任务已记录至：{FAILED_TASKS_FILE}（下次可选择模式2重试）")
    log_message("=" * 80)


if __name__ == "__main__":
    # 初始化环境
    init_env()
    # 选择下载模式
    download_mode = select_download_mode()
    # 开始批量下载
    batch_download(download_mode)