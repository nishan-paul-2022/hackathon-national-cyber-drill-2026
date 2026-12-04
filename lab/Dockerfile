FROM kalilinux/kali-rolling

COPY --from=ghcr.io/astral-sh/uv:0.13.7 /uv /uvx /usr/local/bin/

ENV DEBIAN_FRONTEND=noninteractive
ENV GHIDRA_HEADLESS="/usr/share/ghidra/support/analyzeHeadless"
ENV UV_LINK_MODE=copy
ENV UV_SYSTEM_PYTHON=1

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
      sherlock \
      radare2 \
      hashcat \
      hydra \
      gobuster \
      fcrackzip \
      pdfcrack \
      gnupg \
      socat \
      7zip \
      python3 \
      python3-sympy \
      python3-pycryptodome \
      python3-pwntools \
      python3-pefile \
      python3-capstone \
      python3-yara \
      python3-jsonschema \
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

RUN ln -sf /usr/lib/python3/dist-packages/Cryptodome /usr/lib/python3/dist-packages/Crypto

RUN git clone --depth 1 https://github.com/volatilityfoundation/volatility3.git /opt/volatility3 \
    && ln -sf /opt/volatility3/vol.py /usr/local/bin/vol \
    && chmod +x /opt/volatility3/vol.py

RUN gem install --no-document zsteg

RUN curl -sSL -o /tmp/pwndbg.deb \
       https://github.com/pwndbg/pwndbg/releases/download/2026.10.28/pwndbg_2026.10.28_amd64.deb \
    && apt-get update \
    && apt-get install -y --no-install-recommends /tmp/pwndbg.deb \
    && rm -rf /var/lib/apt/lists/* /tmp/pwndbg.deb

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
