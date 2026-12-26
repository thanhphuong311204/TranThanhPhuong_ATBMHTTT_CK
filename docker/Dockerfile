FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y python3.10 python3-pip git curl
COPY requirements.lock.txt /workspace/requirements.lock.txt
RUN pip3 install --no-cache-dir -r /workspace/requirements.lock.txt
RUN solc-select install 0.4.24 0.4.25 0.5.17 && solc-select use 0.4.25
WORKDIR /workspace
COPY . /workspace
