pcap=${1:-capture-2.pcap}


syns=$(tshark -r "$pcap" -Y 'tcp.flags.syn==1 && tcp.flags.ack==0' -T fields -E separator='|' \
         -e tcp.stream -e ip.ttl -e tcp.window_size_value -e tcp.options.mss_val \
         -e tcp.options.wscale.shift -e tcp.option_kind)

http=$(tshark -r "$pcap" -Y 'http.request.uri=="/admin/login"' -T fields -e tcp.stream | head -1)
sig=$(grep "^$http|" <<< "$syns" | cut -d'|' -f2-)
streams=$(grep -F "|$sig" <<< "$syns" | cut -d'|' -f1 | sort -n)


token=$(tshark -r "$pcap" -Y "tcp.stream in {$(paste -sd, <<< "$streams")}" \
          -T fields -e http.request.line |
        grep -o 'X-Trace: [0-9a-f-]*' | cut -d' ' -f2 | sort -nu | cut -d- -f2 | tr -d '\n')

printf 'firma SYN %s\nnetsec{%s}\n' "$sig" "$token"
