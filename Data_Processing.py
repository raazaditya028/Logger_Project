import pandas as pd
import random
import string
import matplotlib.pyplot as plt

# STEP 1: GENERATE LOGS

LOG_LEVELS = ["INFO", "DEBUG", "ERROR", "WARNING"]
ACTIONS = ["LOGIN", "LOGOUT", "Data Request", "File Upload", "Download"]

def generate_random_string(length=8):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

def generate_log_entry():
    timestamp = pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
    log_level = random.choice(LOG_LEVELS)
    action = random.choice(ACTIONS)
    user = generate_random_string()
    return f"{timestamp} - {log_level} - {action} - User: {user}"


def write_logs_to_file(log_filename, num_entries=200):
    try:
        with open(log_filename, 'w') as file:
            for _ in range(num_entries):
                file.write(generate_log_entry() + '\n')

        print(f"Logs generated and written to {log_filename}")

    except Exception as e:
        print(f"Error writing logs: {e}")

# STEP 2: LOAD & PROCESS

def load_and_process_logs(log_filename):
    try:
        df = pd.read_csv(log_filename, sep=' - ', header=None, names=["Timestamp", "Log_Level", "Actions", "User"], engine='python')

        df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')
        df = df.dropna(subset=['Timestamp'])

        if df.empty:
            print("No valid data found.")
            return None

        # Clean User column
        df['User'] = df['User'].str.replace("User: ", "").str.strip()

        print("\nSample Data:")
        print(df.head())

        df.set_index('Timestamp', inplace=True)

        return df

    except Exception as e:
        print(f"Error processing logs: {e}")
        return None


# STEP 3: ANALYSIS

def analyze_data(df):
    if df is None or df.empty:
        print("No data available for analysis.")
        return

    print("\nLog Level Counts:\n", df['Log_Level'].value_counts())
    print("\nAction Counts:\n", df['Actions'].value_counts())

    print(f"\nTotal Logs: {len(df)}")
    print(f"Unique Users: {df['User'].nunique()}")

    logs_per_day = df.resample('D').size()

    print(f"Average logs/day: {logs_per_day.mean():.2f}")
    print(f"Max logs/day: {logs_per_day.max()}")
# STEP 4: VISUALIZATION

def visualize_trends(df):
    logs_by_day = df.resample('D').size()

    plt.figure(figsize=(10, 5))
    plt.plot(logs_by_day.index, logs_by_day.values, marker='o')

    plt.title("Log Frequency Over Time")
    plt.xlabel("Date")
    plt.ylabel("Number of Logs")
    plt.xticks(rotation=45)
    plt.grid(True)

    plt.tight_layout()
    plt.show()


# MAIN EXECUTION

log_file = "generated_logs.txt"

# Step 1: Generate logs
write_logs_to_file(log_file, 200)

# Step 2: Load logs
df_logs = load_and_process_logs(log_file)

# Step 3: Analyze
analyze_data(df_logs)

# Step 4: Visualize
visualize_trends(df_logs)