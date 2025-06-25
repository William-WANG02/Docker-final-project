FROM docker.cnb.cool/looc/default-dev-env:latest

ARG DEBIAN_FRONTEND=noninteractive

RUN apt update

RUN curl -fsSL https://ollama.com/install.sh | sh

ENV OLLAMA_MODELS=/workspace/deepseek-models

# ENV OLLAMA_HOST=0.0.0.0

ENV OLLAMA_ORIGINS=*
