FROM debian:trixie
COPY hf.tar /
RUN ls /usr/lib/python3/dist-packages/ | grep -i hailo; ls /usr/lib | grep -i hailo
