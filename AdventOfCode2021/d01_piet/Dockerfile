FROM gcc:11
RUN apt update && \
    apt install -y tk tcl && \
    cd /tmp && \
    curl http://www.bertnase.de/npiet/npiet-1.3f.tar.gz -LO && \
    tar xzf npiet-1.3f.tar.gz && \
    cd npiet-1.3f && \
    ./configure && \
    make npiet && \
    mv npiet npietedit /bin/.

CMD ["npiet"]
