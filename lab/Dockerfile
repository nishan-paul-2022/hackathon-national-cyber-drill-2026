FROM kalilinux/kali-rolling

COPY --from=ghcr.io/astral-sh/uv:0.13.7 /uv /uvx /usr/local/bin/

ENV DEBIAN_FRONTEND=noninteractive
ENV GHIDRA_HEADLESS="/usr/share/ghidra/support/analyzeHeadless"
ENV UV_LINK_MODE=copy
ENV UV_SYSTEM_PYTHON=1
ENV UV_TOOL_BIN_DIR=/usr/local/bin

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
      tcpdump \
      net-tools \
      traceroute \
      dnsutils \
      whois \
      arp-scan \
      hping3 \
      python3-scapy \
      nikto \
      whatweb \
      wpscan \
      testdisk \
      ewf-tools \
      bulk-extractor \
      dc3dd \
      plaso \
      lsof \
      psmisc \
      exploitdb \
      enum4linux-ng \
      smbclient \
      smbmap \
      impacket-scripts \
      netexec \
      onesixtyone \
      hashid \
      crunch \
      cewl \
      pngcheck \
      ffmpeg \
      sox \
      gdb-multiarch \
      patchelf \
      checksec \
      hexedit \
      python3-keystone-engine \
      python3-unicorn \
      ropper \
      theharvester \
      recon-ng \
      dnsrecon \
      subfinder \
      clamav \
      lynis \
      chkrootkit \
      rkhunter \
      auditd \
      rsync \
      openscap-scanner \
      libgmp-dev \
      libmpfr-dev \
      libmpc-dev \
      libssl-dev \
      sudo \
      iproute2 \
      iputils-ping \
      openssh-server \
      qpdf \
      poppler-utils \
      upx-ucl \
      wordlists \
      xxd \
      dosfstools \
      mtools \
      fdisk \
    && rm -rf /var/lib/apt/lists/*

RUN ln -sf /usr/lib/python3/dist-packages/Cryptodome /usr/lib/python3/dist-packages/Crypto

RUN git clone --depth 1 https://github.com/volatilityfoundation/volatility3.git /opt/volatility3 \
    && ln -sf /opt/volatility3/vol.py /usr/local/bin/vol \
    && chmod +x /opt/volatility3/vol.py

RUN gem install --no-document zsteg one_gadget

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
    && ln -sf /opt/peass/linpeas.sh /usr/local/bin/linpeas \
    && curl -sSL -o /opt/peass/winPEASx64.exe https://github.com/peass-ng/PEASS-ng/releases/latest/download/winPEASx64.exe \
    && curl -sSL -o /opt/peass/winPEASx86.exe https://github.com/peass-ng/PEASS-ng/releases/latest/download/winPEASx86.exe \
    && curl -sSL -o /opt/peass/winPEAS.bat https://github.com/peass-ng/PEASS-ng/releases/latest/download/winPEAS.bat

RUN curl -sSL -o /tmp/stegseek.deb \
       https://github.com/RickdeJager/stegseek/releases/download/v0.6/stegseek_0.6-1.deb \
    && apt-get update \
    && apt-get install -y --no-install-recommends /tmp/stegseek.deb \
    && rm -rf /var/lib/apt/lists/* /tmp/stegseek.deb

RUN git clone --depth 1 https://github.com/RsaCtfTool/RsaCtfTool.git /opt/RsaCtfTool \
    && uv venv --system-site-packages /opt/RsaCtfTool/.venv \
    && uv pip install --python /opt/RsaCtfTool/.venv/bin/python -r /opt/RsaCtfTool/requirements.txt \
    && printf '#!/bin/sh\nexec env PYTHONPATH=/opt/RsaCtfTool/src /opt/RsaCtfTool/.venv/bin/python -m RsaCtfTool.main "$@"\n' > /usr/local/bin/rsactftool \
    && chmod +x /usr/local/bin/rsactftool

RUN uv tool install holehe

RUN wpscan --update --no-banner

RUN GDBINIT=$(find / -name gdbinit.py -path '*pwndbg*' 2>/dev/null | head -1) \
    && if [ -n "$GDBINIT" ]; then echo "source $GDBINIT" > /root/.gdbinit; fi

WORKDIR /root/workspace

CMD ["/bin/bash"]
