import os
import sys

def main():
    print("Checking environment...")
    
    # Check .tmp directory
    if not os.path.exists('.tmp'):
        try:
            os.makedirs('.tmp')
            print("Created .tmp directory.")
        except Exception as e:
            print(f"Error creating .tmp directory: {e}")
            sys.exit(1)
    else:
        print(".tmp directory exists.")

    print("Environment check passed.")

if __name__ == "__main__":
    main()
