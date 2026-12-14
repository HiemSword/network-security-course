ja4=$(tshark -r capture-2.pcap -Y 'tls.handshake.type==1' -T fields -e tls.handshake.extensions_server_name -e tls.handshake.ja4 | grep syncbridge.example | cut -f2)


echo FLAG: $(tshark -r capture-2.pcap -Y "tls.handshake.ja4==\"$ja4\"" -T fields -e tls.handshake.extensions_server_name | cut -d. -f1)
