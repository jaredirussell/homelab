# Stage 1: Install Jellyfin
FROM ubuntu:24.04 as builder

RUN apt-get update && \
    apt-get install -y --no-install-recommends curl ca-certificates && \
    apt-get clean \
    rm -rf /var/lib/apt/lists/* \
    groupadd jellyfin \
    useradd -m -G jellyfin jellyfin \
    curl -s https://repo.jellyfin.org/install-debuntu.sh - O && \
    curl -s https://repo.jellyfin.org/install-debuntu.sh.sha256sum -O && \
    sha256sum -c install-debuntu.sh.sha256sum

WORKDIR /build

COPY 

CMD ["/bin/bash","-c","[[ $(!!) == install-debuntu.sh: OK "]


# Stage 2: Minimal Rootless Runtime
FROM alpine:3.23

COPY --from=builder /home/jellyfin

EXPOSE 8096/tcp 8920/tcp 7359/udp
