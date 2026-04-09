from modules.requirement_analysis import analyze_requirements
from modules.architecture_planner import plan_architecture
from modules.code_generator import generate_code
from modules.auth_module import generate_auth
from modules.database_module import generate_database
from modules.devops_module import generate_devops
import os
from dotenv import load_dotenv

load_dotenv()

def demo_generate_app():
    requirement = "Build a food delivery app with user login, restaurant listing, cart, and payment integration"
    
    print("🔍 Analyzing requirements...")
    analysis = analyze_requirements(requirement)
    print("Analysis:", analysis)
    
    print("\n🏗️ Planning architecture...")
    architecture = plan_architecture(analysis)
    print("Architecture:", architecture)
    
    print("\n💻 Generating code...")
    code = generate_code(analysis, architecture)
    print("Code generated.")
    
    print("\n🔐 Generating auth...")
    auth = generate_auth(analysis)
    print("Auth:", auth[:500] + "..." if len(auth) > 500 else auth)
    
    print("\n🗄️ Generating database...")
    db = generate_database(analysis, architecture)
    print("Database:", db[:500] + "..." if len(db) > 500 else db)
    
    print("\n🚀 Generating devops...")
    devops = generate_devops(architecture)
    print("DevOps:", devops[:500] + "..." if len(devops) > 500 else devops)
    
    # Output in the specified format
    print("\n" + "="*50)
    print("📌 Project Overview")
    print(analysis.get("overview", ""))
    
    print("\n🧱 Tech Stack")
    print(architecture.get("tech_stack", {}))
    
    print("\n📁 Folder Structure")
    print(architecture.get("folder_structure", ""))
    
    print("\n🧩 Frontend Code")
    for file, content in code.get("frontend", {}).items():
        print(f"File: {file}")
        print(content[:200] + "..." if len(content) > 200 else content)
        print("-"*20)
    
    print("\n🔧 Backend Code")
    for file, content in code.get("backend", {}).items():
        print(f"File: {file}")
        print(content[:200] + "..." if len(content) > 200 else content)
        print("-"*20)
    
    print("\n🗄 Database Schema")
    print(db)
    
    print("\n🔐 Authentication Flow")
    print(auth)
    
    print("\n🚀 Deployment Guide")
    print(devops)

if __name__ == "__main__":
    demo_generate_app()