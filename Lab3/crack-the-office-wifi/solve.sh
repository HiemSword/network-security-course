for p in $(hashcat ./hash -m 22000 -a 3 'Acme?d?d?d?d?d?d' --show | cut -d ':' -f 2 | uniq); do
  echo "trying $p"

  tshark -r capture-2.pcap -Y "http.request" -T fields -e "text" \
    -o wlan.enable_decryption:TRUE \
    -o "uat:80211_keys:\"wpa-pwd\",\"$p:Acme-WiFi\""
done
