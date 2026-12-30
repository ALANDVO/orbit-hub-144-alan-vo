#!/usr/bin/env python3
"""CLI tool to run craft floor quality gate checks."""

import sys
import os
import json
import asyncio

# Add backend directory to path so app imports work regardless of CWD
_script_dir = os.path.dirname(os.path.abspath(__file__))
_backend_dir = os.path.abspath(os.path.join(_script_dir, '..'))
if _backend_dir not in sys.path:
    sys.path.insert(0, _backend_dir)

from app.main import create_app
from app.core.config import get_settings, Settings
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.pool import StaticPool
from app.core.database import Base, get_db
from httpx import AsyncClient, ASGITransport


def main():
    if len(sys.argv) < 3:
        print("Usage: craft_floor_check.py <content_after> [content_before] [design_system_id]")
        print("  content_after:   The CSS/TS content after modification (required)")
        print("  content_before:  The CSS/TS content before modification (optional, default: '')")
        print("  design_system_id: Optional database design system ID (optional, default: None)")
        sys.exit(2)
    
    content_after = sys.argv[1]
    content_before = sys.argv[2] if len(sys.argv) > 2 else ""
    design_system_id = int(sys.argv[3]) if len(sys.argv) > 3 else None
    
    # Create app and test client
    try:
        app = create_app()
        
        engine = create_async_engine(
            "sqlite+aiosqlite:///:memory:",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
            echo=False,
        )
        
        async def override_get_db():
            async with async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)() as session:
                yield session
        
        app.dependency_overrides[get_db] = override_get_db
        
    except ImportError as e:
        print(json.dumps({
            "error": f"Failed to initialize application: {e}",
            "passed": None,
            "violations": [],
            "warnings": [],
            "advisories": []
        }, indent=2))
        sys.exit(2)
        return
    
    # Make the API call
    async def run_check():
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            payload = {
                "file_path": "/stdin",
                "content_before": content_before,
                "content_after": content_after,
            }
            if design_system_id is not None:
                payload["design_system_id"] = design_system_id
            
            response = await client.post(
                "/api/v1/design-systems/craft-floor/check",
                json=payload,
            )
            return response.json()
    
    result = asyncio.run(run_check())
    
    passed = result.get("passed", False)
    violations = result.get("violations", [])
    warnings = result.get("warnings", [])
    advisories = result.get("advisories", [])
    
    output = {
        "passed": passed,
        "violations": violations,
        "warnings": warnings,
        "advisories": advisories,
    }
    
    print(json.dumps(output, indent=2))
    
    if not passed:
        sys.exit(1)  # violations found
    else:
        sys.exit(0)  # passed


if __name__ == "__main__":
    main()
