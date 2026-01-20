#!/bin/bash

cpu_limit=80
disk_limit=80
memory_limit=80

send_alert(){
    echo "$(tput setaf1)alert: $1 usou o limite. valor concorrente: $2%$(tput sgr0)"
}

cpu_uso=$(top -bn1 | grep "Cpu(s)" | awk '{print 100 - $8}')
cpu_uso=${cpu_uso%.*}

echo "uso da CPU: $cpu_uso%"

if [[ "$cpu_uso" -ge "$cpu_limit" ]]; then
    send_alert "CPU" "$cpu_uso"
    sleep 2
fi
