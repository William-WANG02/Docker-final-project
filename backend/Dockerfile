# 目标：书写dockerfile，构建一个/backend后端服务的镜像

# 要求:
# 1. 依赖 python:3.11-slim 作为[基础镜像]

# 2. 设定[工作目录] /app

# 3. [运行shell指令]安装系统依赖
#    - 通过 apt-get 安装依赖
#    - 首先 apt-get update 更新索引，并通过 apt-get install 安装相关工具包，包含了 build-essential、default-libmysqlclient-dev、pkg-config、netcat-traditional

# 4. [拷贝] pip依赖列表文件 requirements.txt 到容器当前工作目录 .

# 5. [运行shell指令]使用 pip 安装python依赖包（按照 requirements.txt 内容）
#   、、、
#     pip install --no-cache-dir -r requirements.txt
#   、、、

# 6. [拷贝]宿主机当前上下文目录 整体拷贝至 容器上下文目录 下

# 7. [运行shell指令]通过 mkdir命令 新建叫做 uploads 的文件目录

# 8. 设置[环境变量]
#   、、、
#   PYTHONPATH=/app
#   ENVIRONMENT=production
#   、、、

# 9. [拷贝] 宿主机entrypoint.sh文件 到 容器上下文目录

# 10.[运行shell指令] 为entrypoint.sh文件增加可执行权限
#   、、、
#   chmod +x entrypoint.sh
#   、、、

# 11.设置[容器运行入口点] 为 entrypoint.sh 文件



# 目标：书写dockerfile，构建一个/backend后端服务的镜像

# 要求:
# 1. 依赖 python:3.11-slim 作为[基础镜像]
FROM python:3.11-slim

# 2. 设定[工作目录] /app
WORKDIR /app

# 3. [运行shell指令]安装系统依赖
#    - 通过 apt-get 安装依赖
#    - 首先 apt-get update 更新索引，并通过 apt-get install 安装相关工具包，包含了 build-essential、default-libmysqlclient-dev、pkg-config、netcat-traditional
RUN apt-get update && apt-get install -y \
  build-essential \
  default-libmysqlclient-dev \
  pkg-config \
  netcat-traditional \
  && rm -rf /var/lib/apt/lists/*

# 4. [拷贝] pip依赖列表文件 requirements.txt 到容器当前工作目录 .
COPY requirements.txt .

# 5. [运行shell指令]使用 pip 安装python依赖包（按照 requirements.txt 内容）
#   、、、
#     pip install --no-cache-dir -r requirements.txt
#   、、、
RUN pip install --no-cache-dir -r requirements.txt

# 6. [拷贝]宿主机当前上下文目录 整体拷贝至 容器上下文目录 下
COPY . .

# 7. [运行shell指令]通过 mkdir命令 新建叫做 uploads 的文件目录
RUN mkdir -p uploads

# 8. 设置[环境变量]
#   、、、
#   PYTHONPATH=/app
#   ENVIRONMENT=production
#   、、、
ENV PYTHONPATH=/app
ENV ENVIRONMENT=production

# 9. [拷贝] 宿主机entrypoint.sh文件 到 容器上下文目录
COPY entrypoint.sh .

# 10.[运行shell指令] 为entrypoint.sh文件增加可执行权限
#   、、、
#   chmod +x entrypoint.sh
#   、、、
RUN chmod +x entrypoint.sh

# 11.设置[容器运行入口点] 为 entrypoint.sh 文件
ENTRYPOINT ["./entrypoint.sh"]