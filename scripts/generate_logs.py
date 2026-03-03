import random
from datetime import datetime, timedelta

ips = ["192.168.1.10", "10.0.0.5", "172.16.0.3", "45.33.32.156"]
users = ["root", "admin", "ubuntu", "test", "oracle"]

start = datetime.now()
lines = []

# Simulate brute force: 250 failed attempts from attacker IP
attacker_ip = "45.33.32.156"
for i in range(250):
    t = start + timedelta(seconds=i*2)
    timestamp = t.strftime("%b %d %H:%M:%S")
    user = random.choice(users)
    lines.append(f"{timestamp} server1 sshd[1234]: Failed password for {user} from {attacker_ip} port {random.randint(1024,65535)} ssh2")

# Add normal legitimate traffic as noise
for i in range(30):
    t = start + timedelta(seconds=random.randint(0,600))
    timestamp = t.strftime("%b %d %H:%M:%S")
    ip = random.choice(ips[:3])
    lines.append(f"{timestamp} server1 sshd[5678]: Accepted password for ubuntu from {ip} port 22 ssh2")
# Simulate attacker successfully breaking in
lines.append(f"{start.strftime('%b %d %H:%M:%S')} server1 sshd[5678]: Accepted password for root from 45.33.32.156 port 22 ssh2")
random.shuffle(lines)

with open("ssh_auth.log", "w") as f:
    f.write("\n".join(lines))

print("✅ ssh_auth.log generated successfully!")