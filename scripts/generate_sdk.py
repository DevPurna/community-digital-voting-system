import subprocess
import os
import sys

def generate_sdk():
    """Generate Python SDK from OpenAPI spec"""
    
    print("Starting SDK generation...")
    
    # Check if backend is running
    print("Make sure your FastAPI backend is running on http://localhost:8000")
    input("Press Enter when backend is ready...")
    
    # Generate SDK
    try:
        cmd = [
            "openapi-generator-cli",
            "generate",
            "-i", "http://localhost:8000/openapi.json",
            "-g", "python",
            "-o", "voting_sdk",
            "--package-name", "voting_sdk",
            "--additional-properties=projectName=voting-sdk,packageVersion=1.0.0"
        ]
        
        subprocess.run(cmd, check=True)
        print("\n✅ SDK generated successfully in 'voting_sdk/' directory")
        
        # Install SDK
        print("\nInstalling SDK...")
        os.chdir("voting_sdk")
        subprocess.run([sys.executable, "setup.py", "install"], check=True)
        print("✅ SDK installed successfully")
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error generating SDK: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    generate_sdk()