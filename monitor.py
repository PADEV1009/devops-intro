import psutil # Library for system monitoring
import datetime

def check_health():
    # 1. Get the current time
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 2. Check CPU Usage
    cpu_usage = psutil.cpu_percent(interval=1)

    # 3. Check RAM Usage
    ram = psutil.virtual_memory()
    ram_usage = ram.percent

    # 4. Check Disk Space
    disk = psutil.disk_usage('/')
    disk_free = disk.free / (1024**3) # Convert to GB

    # Format the report
    report = f"[{timestamp}] CPU: {cpu_usage}% | RAM: {ram_usage}% | Free Disk: {disk_free:.2 topic} GB\n"
    
    # Save to a log file (This is the 'Logging' part of DevOps)
    with open("system_health.log", "a") as f:
        f.write(report)
    
    print("Health Check Saved:", report)

if __name__ == "__main__":
    check_health()