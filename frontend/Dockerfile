# 目标：书写dockerfile，构建一个/frontend前端服务的镜像

# 要求:
# 采用多阶段构建，第一阶段为build阶段，第二阶段为运行阶段

# 一、build阶段构建
# 1.依赖 node:20-alpine 作为[基础镜像], 构建阶段别名 builder
# 2.设置环境变量
#     - PNPM_HOME="/pnpm"
#     - PATH="$PNPM_HOME:$PATH"
# 3. 运行shell指令 使用npm安装pnpm@8工具包
#     扩展知识：npm为后端语言nodejs的包管理器， 安装命令为
#     、、、
#     npm install -g xxx
#     、、、
# 4. 设置工作目录 /app
# 5. 运行shell指令 使用apk命令安装 libc6-compat、git安装命令为
#     、、、
#     apk add --no-cache xxx yyy
#     、、、
# 6. 拷贝 当前工程下的package.json文件 和 pnpm-lock.yaml 两个文件
#    到Docker镜像的当前工作目录
# 7. 运行shell指令 使用 pnpm 依据 pnpm-lock.yaml文件 安装依赖
#     、、、
#     pnpm install --frozen-lockfile
#     、、、
#     扩展知识：
#     - pnpm也是一种nodejs的包管理工具，相比npm而言，它在安装包的依赖管理上有优化。
#     - pnpm-lock.yaml是pnpm包管理器的依赖锁文件，可以确保在任何环境下执行 pnpm install 时都能安装完全一致的依赖版本。
# 8. 拷贝 宿主机当前上下文目录 到 容器上下文目录
# 9. 运行shell指令 使用pnpm打包前端工程
#     、、、
#     pnpm build
#     、、、



# 二、运行阶段构建

# 1. 依赖 node:20-alpine 作为[基础镜像]
# 2. 设置环境变量 NODE_ENV=production NEXT_TELEMETRY_DISABLED=1
# 3. 运行shell指令 为nextjs web服务器框架用户 设置正确的权限
#     、、、
#     addgroup nodejs
#     adduser -SDH nextjs
#     mkdir .next
#     chown nextjs:nodejs .next
#     、、、
# 4. 拷贝 builder构建阶段的产物 到 镜像的当前工作目录
#     - 产物1: /app/.next/standalone  目标路径：容器的当前目录 ./
#     - 产物2: /app/.next/static  目标路径：容器目录 ./.next/static
#     - 产物3: /app/public  目标路径：容器目录 ./public
#     注意：拷贝时通过参数 --chown=nextjs:nodejs 更改文件的用户组 为 nodejs组，nextjs用户
#     扩展知识：
#         - 在 Linux 系统中，用户和用户组是权限管理的核心机制
#         - 这里的所属组（Group）即为：nodejs
#         - 这里的文件所有者（User）即为：nextjs
#         - 在 Docker 容器中，通过 --chown=nextjs:nodejs 这类指令修改文件的所有者和所属组，核心目的是增强安全性和规范权限管理：
# 5. 指定用户为nextjs
# 6. 设置服务暴露端口为3000
# 7. 设置环境变量 PORT=3000 HOSTNAME="0.0.0.0"
# 8. 设置容器运行启动命令 node server.js



FROM node:20-alpine AS builder
ENV PNPM_HOME="/pnpm"
ENV PATH="$PNPM_HOME:$PATH"
RUN npm install -g pnpm@8
WORKDIR /app
RUN apk add --no-cache libc6-compat git
COPY package.json pnpm-lock.yaml ./
RUN pnpm install --frozen-lockfile
COPY . .
RUN pnpm build




FROM node:20-alpine
ENV NODE_ENV production
ENV NEXT_TELEMETRY_DISABLED 1
RUN addgroup nodejs
RUN adduser -SDH nextjs
RUN mkdir .next
RUN chown nextjs:nodejs .next
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static
COPY --from=builder --chown=nextjs:nodejs /app/public ./public
USER nextjs
EXPOSE 3000
ENV PORT 3000
ENV HOSTNAME "0.0.0.0"
# HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 CMD [ "wget", "-q0", "http://localhost:3000/health" ]
CMD ["node", "server.js"]