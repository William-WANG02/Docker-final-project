FROM docker.cnb.cool/looc/default-dev-env:latest

ARG DEBIAN_FRONTEND=noninteractive

RUN apt update

# 新增：安装Python3和pip，并设置别名
RUN apt-get update && \
    apt-get install -y python3 python3-pip && \
    echo "alias python=python3" >> ~/.bashrc && \
    echo "alias pip=pip3" >> ~/.bashrc && \
    rm -rf /var/lib/apt/lists/*

# 指定字符集支持命令行输入中文（根据需要选择字符集）
ENV LANG C.UTF-8
ENV LANGUAGE C.UTF-8

# 新增：验证Python安装（构建时会输出版本信息）
RUN python3 --version && pip3 --version

RUN curl -fsSL https://ollama.com/install.sh | sh

ENV OLLAMA_MODELS=/workspace/deepseek-models

# ENV OLLAMA_HOST=0.0.0.0

ENV OLLAMA_ORIGINS=*
