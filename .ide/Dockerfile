FROM docker.cnb.cool/looc/default-dev-env:latest

ARG DEBIAN_FRONTEND=noninteractive

# 合并apt操作，减少镜像层
RUN apt-get update && \
    apt-get install -y python3 python3-pip && \
    rm -rf /var/lib/apt/lists/*

# 创建符号链接
RUN ln -sf /usr/bin/python3 /usr/bin/python && \
    ln -sf /usr/bin/pip3 /usr/bin/pip

# 指定字符集支持命令行输入中文
ENV LANG=C.UTF-8
ENV LANGUAGE=C.UTF-8

# 验证Python安装
RUN python --version && pip --version

# 安装Ollama
RUN curl -fsSL https://ollama.com/install.sh | sh

# Ollama配置
ENV OLLAMA_MODELS=/workspace/deepseek-models
# 监听所有接口
ENV OLLAMA_HOST=0.0.0.0
ENV OLLAMA_ORIGINS=*