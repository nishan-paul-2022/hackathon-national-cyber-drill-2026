FROM kalilinux/kali-rolling

ENV DEBIAN_FRONTEND=noninteractive
ENV PATH="/opt/ctf-venv/bin:${PATH}"
ENV GHIDRA_HEADLESS="/usr/share/ghidra/support/analyzeHeadless"

RUN echo "wireshark-common wireshark-common/install-setuid boolean false" | debconf-set-selections

RUN apt-get update && apt-get install -y --no-install-recommends \
      sleuthkit \
      binwalk \
      foremost \
      ffuf \
      sqlmap \
      tshark \
      john \
      gdb \
      libimage-exiftool-perl \
      jq \
      nmap \
      steghide \
      seclists \
      ghidra \
      metasploit-framework \
      zaproxy \
      python3 \
      python3-venv \
      python3-pip \
      ruby \
      ruby-dev \
      build-essential \
      curl \
      wget \
      git \
      unzip \
      ca-certificates \
      vim \
      less \
      file \
      binutils \
      ltrace \
      strace \
      netcat-traditional \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /tmp/requirements.txt
RUN python3 -m venv /opt/ctf-venv \
    && /opt/ctf-venv/bin/pip install --no-cache-dir --timeout 120 --retries 10 --upgrade pip \
    && /opt/ctf-venv/bin/pip install --no-cache-dir --timeout 120 --retries 10 -r /tmp/requirements.txt

RUN curl -sSL -o /tmp/pwndbg.deb \
       https://github.com/pwndbg/pwndbg/releases/download/2026.10.28/pwndbg_2026.10.28_amd64.deb \
    && apt-get update \
    && apt-get install -y --no-install-recommends /tmp/pwndbg.deb \
    && rm -rf /var/lib/apt/lists/* /tmp/pwndbg.deb

RUN gem install --no-document zsteg

RUN mkdir -p /opt/chainsaw \
    && curl -sSL -o /tmp/chainsaw.tar.gz \
       https://github.com/WithSecureLabs/chainsaw/releases/latest/download/chainsaw_x86_64-unknown-linux-gnu.tar.gz \
    && tar -xzf /tmp/chainsaw.tar.gz -C /opt/chainsaw --strip-components=1 \
    && ln -sf /opt/chainsaw/chainsaw /usr/local/bin/chainsaw \
    && rm -f /tmp/chainsaw.tar.gz

RUN mkdir -p /opt/peass \
    && curl -sSL -o /opt/peass/linpeas.sh \
       https://github.com/peass-ng/PEASS-ng/releases/latest/download/linpeas.sh \
    && chmod +x /opt/peass/linpeas.sh \
    && ln -sf /opt/peass/linpeas.sh /usr/local/bin/linpeas

RUN GDBINIT=$(find / -name gdbinit.py -path '*pwndbg*' 2>/dev/null | head -1) \
    && if [ -n "$GDBINIT" ]; then echo "source $GDBINIT" > /root/.gdbinit; fi

WORKDIR /root/workspace

CMD ["/bin/bash"]
