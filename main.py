import subprocess
import sys
import time
import signal

def main():
    print(" Starting Real-Time Weather ETL Pipeline + Streamlit Dashboard...")

    # Start ETL
    etl_process = subprocess.Popen([sys.executable, "-m", "src.pipeline"])
    print("✅ ETL Pipeline Started")

    time.sleep(2)

    # Start Streamlit
    dashboard_process = subprocess.Popen(["streamlit", "run", "dashboard/app.py"])
    print(" Streamlit Dashboard Running!")

    try:
        # Wait indefinitely
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n Ctrl+C detected! Stopping processes...")

        # Kill ETL
        etl_process.terminate()
        etl_process.wait()

        # Kill Dashboard
        dashboard_process.terminate()
        dashboard_process.wait()

        print(" All processes stopped cleanly.")


if __name__ == "__main__":
    main()
