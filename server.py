# # # from mcp.server.fastmcp import FastMCP
# # # import requests
# # # from requests.auth import HTTPBasicAuth
# # # import json


# # # @mcp.tool()
# # # def get_project_list() -> str:
# # #     """Get the list of projects -- This is a tool to get the list of projects and their detais in json format"""
# # #     url = "https://raosupriya350.atlassian.net/rest/api/3/project"
# # #     auth = HTTPBasicAuth("raosupriya350@gmail.com", "ATATT3xFfGF0N1Q5DpSHnjBLJo5ldTTnAtDyVmhQTo_c44m5X-CWG2Kb0DEdgE_Wg1tTkUgqHY_25TlEJa__OzBCI_yXO_yLZQA-kvY9frz7VWVORMGbIshU8hqZXWoMrP7Tlddm9TGLiKfq_ope4RVZFfdltFHYg9AtsS3VD4kF5sZ-mu4n6d4=9B5BBEA8")
# # #     headers = {
# # #         "Accept": "application/json"
# # #     }
# # #     response = requests.request("GET", url, headers=headers, auth=auth)
# # #     return response.text

# # # if __name__ == "__main__":
# # #     mcp.run(transport="sse")

# # from mcp.server.fastmcp import FastMCP
# # import requests
# # from requests.auth import HTTPBasicAuth

# # # Instantiate FastMCP
# # mcp = FastMCP()

# # @mcp.tool()
# # def get_project_list() -> str:
# #     """
# #     Get the list of projects from Jira.
# #     """ 
# #     print("Getting the list of projects from Jira")
# #     url = "https://raosupriya350.atlassian.net/rest/api/3/project/search"
# #     auth = HTTPBasicAuth("raosupriya350@gmail.com", "ATATT3xFfGF0N1Q5DpSHnjBLJo5ldTTnAtDyVmhQTo_c44m5X-CWG2Kb0DEdgE_Wg1tTkUgqHY_25TlEJa__OzBCI_yXO_yLZQA-kvY9frz7VWVORMGbIshU8hqZXWoMrP7Tlddm9TGLiKfq_ope4RVZFfdltFHYg9AtsS3VD4kF5sZ-mu4n6d4=9B5BBEA8")
# #     headers = {
# #         "Accept": "application/json"
# #     }
# #     response = requests.get(url, auth=auth, headers=headers)
# #     response.raise_for_status()  # Raise error if request failed
# #     return response.text

# # @mcp.tool()
# # def create_issue_task() -> str:
# #     """
# #     Create a new issue as task in Jira. You need to know about the project id and issue type id to create an issue. Use "create_issue_task" tool to create an issue.
# #     :param project_id: The id of the project
# #     :param issue_type_id: The id of the issue type
# #     :param summary: The summary of the issue
# #     :return: The response from the Jira API
# #     """
# #     print("Creating a new issue in Jira")
# #     url = "https://raosupriya350.atlassian.net/rest/api/3/issue"
# #     auth = HTTPBasicAuth("raosupriya350@gmail.com", "ATATT3xFfGF0N1Q5DpSHnjBLJo5ldTTnAtDyVmhQTo_c44m5X-CWG2Kb0DEdgE_Wg1tTkUgqHY_25TlEJa__OzBCI_yXO_yLZQA-kvY9frz7VWVORMGbIshU8hqZXWoMrP7Tlddm9TGLiKfq_ope4RVZFfdltFHYg9AtsS3VD4kF5sZ-mu4n6d4=9B5BBEA8")
# #     headers = {
# #         "Accept": "application/json",
# #         "Content-Type": "application/json"
# #     }
# #     response = requests.post(url, auth=auth, headers=headers)
# #     response.raise_for_status()
# #     return response.text

# # if __name__ == "__main__":
# #     mcp.run(transport="sse")


# from fastmcp import FastMCP
# import httpx
# import json

# # Load OpenAPI schema for Jira
# with open("openapi.json", "r") as f:
#     openapi_spec = json.load(f)

# # Configure your Jira credentials (secure via env vars, secrets, etc.)
# JIRA_BASE_URL = "https://raosupriya350.atlassian.net"
# EMAIL = "raosupriya350@gmail.com"
# API_TOKEN = "ATATT3xFfGF0N1Q5DpSHnjBLJo5ldTTnAtDyVmhQTo_c44m5X-CWG2Kb0DEdgE_Wg1tTkUgqHY_25TlEJa__OzBCI_yXO_yLZQA-kvY9frz7VWVORMGbIshU8hqZXWoMrP7Tlddm9TGLiKfq_ope4RVZFfdltFHYg9AtsS3VD4kF5sZ-mu4n6d4=9B5BBEA8"

# # Create an async HTTP client with basic auth for all requests
# client = httpx.AsyncClient(
#     base_url=JIRA_BASE_URL,
#     auth=(EMAIL, API_TOKEN),
#     headers={"Accept": "application/json"}
# )

# # Instantiate the FastMCP server using automatic schema conversion
# mcp = FastMCP.from_openapi(
#     openapi_spec=openapi_spec,  # Dict loaded from your OpenAPI JSON
#     client=client               # Async HTTP client for making API requests
# )

# # Optional: Add pre/post-processing logic for specific endpoints if needed:
# # def filter_projects(result):
# #     # customize MCP output, e.g., only project keys/names
# #     return [ {"key": p["key"], "name": p["name"]} for p in result.get("values", []) ]
# # mcp.postprocess_map["/rest/api/3/project/search"] = filter_projects

# if __name__ == "__main__":
#     mcp.run(transport="sse")


# from fastmcp import FastMCP
# import httpx
# import json

# # Load OpenAPI schema for Jira
# with open("openapi.json", "r") as f:
#     openapi_spec = json.load(f)

# JIRA_BASE_URL = "https://raosupriya350.atlassian.net"
# EMAIL = "raosupriya350@gmail.com"
# API_TOKEN = "YOUR_API_TOKEN_HERE"  # replace as needed

# client = httpx.AsyncClient(
#     base_url=JIRA_BASE_URL,
#     auth=(EMAIL, API_TOKEN),
#     headers={"Accept": "application/json"}
# )

# # Custom FastMCP subclass for logging
# class LoggingFastMCP(FastMCP):
#     async def handle_tool_call(self, tool_name, parameters, *args, **kwargs):
#         print(f"Tool called: {tool_name} with parameters: {parameters}")
#         return await super().handle_tool_call(tool_name, parameters, *args, **kwargs)

# # Instantiate the FastMCP server using automatic schema conversion
# mcp = LoggingFastMCP.from_openapi(
#     openapi_spec=openapi_spec,
#     client=client
# )

# if __name__ == "__main__":
#     # Print available tools with descriptions
#     print("\nAvailable MCP tools:")
#     for tool_name, tool in mcp.tools.items():
#         print(f"- {tool_name}: {tool.description if hasattr(tool, 'description') else tool.__doc__}")
#     print("\nStarting MCP SSE server...\n")
#     mcp.run(transport="sse")




#######################################VERSION 2###########################################
# server.py
# """
# Jira OpenAPI -> FastMCP server (inspector-ready)

# Usage:
#   - Configure env:
#       export JIRA_BASE_URL="https://your-domain.atlassian.net"
#       export JIRA_EMAIL="[email protected]"
#       export JIRA_API_TOKEN="ATLAS_API_TOKEN"
#       export OPENAPI_PATH="./openapi.json"

#   - Run normally:
#       uv run server.py

#   - Run with Inspector UI (see docs and instructions below):
#       npx @modelcontextprotocol/inspector uv run server.py
# """
# from __future__ import annotations
# import os
# import json
# import asyncio
# import httpx
# from typing import Any

# # Import FastMCP and helpers
# from fastmcp import FastMCP
# from fastmcp.server.openapi import RouteMap, MCPType, HTTPRoute, OpenAPITool, OpenAPIResource, OpenAPIResourceTemplate

# # ---- Logging subclass to trace tool calls
# class LoggingFastMCP(FastMCP):
#     async def handle_tool_call(self, tool_name: str, parameters: dict, *args, **kwargs) -> Any:
#         # print to stdout so Inspector / terminal shows the trace
#         print(f"[MCP][TOOL CALL] {tool_name} called with parameters: {parameters}")
#         return await super().handle_tool_call(tool_name, parameters, *args, **kwargs)

# # ---- Helpers
# def env(name: str, required: bool = True, default: str | None = None) -> str | None:
#     v = os.getenv(name, default)
#     if required and (v is None or v == ""):
#         raise RuntimeError(f"Environment variable {name} is required")
#     return v

# def build_http_client(base_url: str, email: str | None = None, token: str | None = None) -> httpx.AsyncClient:
#     """
#     Build an httpx AsyncClient with optional Basic auth header for Jira.
#     """
#     headers = {"Accept": "application/json", "User-Agent": "jira-openapi-mcp/1.0"}
#     # If email + token provided, use basic auth header (Atlassian)
#     if email and token:
#         # HTTP Basic auth handled by httpx via auth=(user,pass) argument too; we'll use auth tuple.
#         return httpx.AsyncClient(base_url=base_url.rstrip("/"), auth=(email, token), headers=headers, timeout=30.0)
#     return httpx.AsyncClient(base_url=base_url.rstrip("/"), headers=headers, timeout=30.0)

# # ---- Load OpenAPI spec and create MCP
# def build_mcp_from_openapi() -> LoggingFastMCP:
#     OPENAPI_PATH = "./openapi.json"
#     JIRA_BASE_URL = "https://raosupriya350.atlassian.net"
#     EMAIL = "raosupriya350@gmail.com"
#     API_TOKEN = "ATATT3xFfGF0N1Q5DpSHnjBLJo5ldTTnAtDyVmhQTo_c44m5X-CWG2Kb0DEdgE_Wg1tTkUgqHY_25TlEJa__OzBCI_yXO_yLZQA-kvY9frz7VWVORMGbIshU8hqZXWoMrP7Tlddm9TGLiKfq_ope4RVZFfdltFHYg9AtsS3VD4kF5sZ-mu4n6d4=9B5BBEA8"

#     # Load openapi.json
#     with open(OPENAPI_PATH, "r", encoding="utf-8") as f:
#         openapi_spec = json.load(f)

#     client = build_http_client(JIRA_BASE_URL, email=EMAIL, token=API_TOKEN)

#     # OPTIONAL: customize route maps (exclude admin/internal endpoints)
#     route_maps = [
#         # exclude admin/ and internal-tagged routes
#         RouteMap(pattern=r"^/admin/.*", mcp_type=MCPType.EXCLUDE),
#         RouteMap(tags={"internal"}, mcp_type=MCPType.EXCLUDE),
#         # default fallback: everything else becomes a TOOL (FastMCP default)
#     ]

#     mcp = LoggingFastMCP.from_openapi(
#         openapi_spec=openapi_spec,
#         client=client,
#         name="jira-openapi-mcp",
#         route_maps=route_maps,
#         # you may add tags={"jira","openapi"} if desired
#     )

#     return mcp

# # ---- Server: print inventory using ToolManager and run
# def pretty_print_component(route: HTTPRoute, component) -> None:
#     # route: has .method and .path; component could be OpenAPITool/OpenAPIResource/etc
#     comp_type = type(component).__name__
#     name = getattr(component, "name", getattr(component, "operation_id", None)) or getattr(component, "key", "<no-name>")
#     desc = getattr(component, "description", "") or getattr(component, "__doc__", "")
#     # _meta often contains original OpenAPI content including tags
#     meta = getattr(component, "_meta", None)
#     tags = None
#     try:
#         # FastMCP stores openapi tags in meta._fastmcp.tags per docs
#         tags = meta._fastmcp.tags if meta and hasattr(meta, "_fastmcp") and hasattr(meta._fastmcp, "tags") else None
#     except Exception:
#         tags = None

#     print(f"- {name}  ({comp_type})")
#     print(f"    http: {route.method} {route.path}")
#     if tags:
#         print(f"    openapi tags: {tags}")
#     if desc:
#         # print first 200 chars to keep output readable
#         print(f"    desc: {desc[:200].strip()}{'...' if len(desc) > 200 else ''}")

# async def list_and_print_components(mcp: LoggingFastMCP) -> None:
#     # Access ToolManager to get components (server-side inspection)
#     tm = mcp.tool_manager
#     # tool_manager.list_tools() returns a sequence of Tool objects (includes tools/resources/templates)
#     components = tm.list_tools()
#     print("\nMCP components discovered (via ToolManager.list_tools):\n")
#     for comp in components:
#         # comp._route is the HTTPRoute bound to it (if present). Use safe accessors.
#         route = getattr(comp, "_route", None)
#         if route is None:
#             # fallback: some components may not have _route; just print name/desc
#             name = getattr(comp, "name", getattr(comp, "key", "<no-name>"))
#             desc = getattr(comp, "description", "")
#             print(f"- {name}: {desc[:200]}")
#         else:
#             pretty_print_component(route, comp)
#     print(f"\nTotal components: {len(components)}\n")

# def main():
#     mcp = build_mcp_from_openapi()
#     # Print summary using tool_manager (server-side)
#     # We run the async listing before launching run (tool_manager methods may be sync/async depending on version)
#     try:
#         # run the async component listing if available
#         asyncio.run(list_and_print_components(mcp))
#     except Exception as e:
#         print("[WARN] Error while listing components:", e)

#     print("[MCP] Starting MCP server (transport='sse') - open Inspector UI to explore tools.")
#     # Use SSE transport so Inspector can connect
#     mcp.run(transport="sse")

# if __name__ == "__main__":
#     main()


"""
Jira OpenAPI -> FastMCP server with schema validation and fixes

This version includes:
1. Schema validation to fix missing properties issues
2. Route filtering to exclude problematic endpoints
3. Custom schema normalization for OpenAI compatibility
4. Better error handling and logging
"""
from __future__ import annotations
import os
import json
import asyncio
import httpx
from typing import Any, Dict, List, Optional
import copy

# Import FastMCP and helpers
from fastmcp import FastMCP
from fastmcp.server.openapi import RouteMap, MCPType, HTTPRoute, OpenAPITool, OpenAPIResource, OpenAPIResourceTemplate

class SchemaValidationError(Exception):
    """Raised when a schema validation fails"""
    pass

def validate_and_fix_openapi_schema(openapi_spec: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate and fix common OpenAPI schema issues that cause MCP/OpenAI problems.
    
    Common fixes:
    1. Ensure all operation parameters have proper schemas
    2. Add missing 'properties' fields to object schemas
    3. Remove or fix malformed parameter definitions
    4. Normalize parameter types
    """
    fixed_spec = copy.deepcopy(openapi_spec)
    
    def fix_parameter_schema(param: Dict[str, Any]) -> Dict[str, Any]:
        """Fix individual parameter schema issues"""
        if 'schema' not in param:
            # Add a basic string schema if missing
            param['schema'] = {'type': 'string'}
        
        schema = param['schema']
        
        # If schema is an object type but missing properties, add empty properties
        if schema.get('type') == 'object' and 'properties' not in schema:
            schema['properties'] = {}
            if 'required' not in schema:
                schema['required'] = []
        
        # Ensure basic types have proper definitions
        if not schema.get('type'):
            schema['type'] = 'string'  # Default to string
            
        return param

    def fix_request_body_schema(request_body: Dict[str, Any]) -> Dict[str, Any]:
        """Fix request body schema issues"""
        if 'content' in request_body:
            for media_type, content in request_body['content'].items():
                if 'schema' in content:
                    schema = content['schema']
                    if schema.get('type') == 'object' and 'properties' not in schema:
                        schema['properties'] = {}
                        if 'required' not in schema:
                            schema['required'] = []
        return request_body

    # Process all paths and operations
    paths_to_remove = []
    
    for path, path_item in fixed_spec.get('paths', {}).items():
        operations_to_remove = []
        
        for method, operation in path_item.items():
            if method.lower() not in ['get', 'post', 'put', 'delete', 'patch', 'head', 'options', 'trace']:
                continue
                
            try:
                # Fix parameters
                if 'parameters' in operation:
                    fixed_params = []
                    for param in operation['parameters']:
                        try:
                            fixed_param = fix_parameter_schema(param)
                            fixed_params.append(fixed_param)
                        except Exception as e:
                            print(f"[WARN] Skipping malformed parameter in {method.upper()} {path}: {e}")
                            continue
                    operation['parameters'] = fixed_params
                
                # Fix request body
                if 'requestBody' in operation:
                    try:
                        operation['requestBody'] = fix_request_body_schema(operation['requestBody'])
                    except Exception as e:
                        print(f"[WARN] Removing malformed requestBody from {method.upper()} {path}: {e}")
                        del operation['requestBody']
                
                # Ensure operation has required fields
                if 'operationId' not in operation:
                    operation['operationId'] = f"{method}_{path.replace('/', '_').replace('{', '').replace('}', '')}"
                
                if 'summary' not in operation:
                    operation['summary'] = f"{method.upper()} {path}"
                    
            except Exception as e:
                print(f"[WARN] Removing problematic operation {method.upper()} {path}: {e}")
                operations_to_remove.append(method)
        
        # Remove problematic operations
        for method in operations_to_remove:
            del path_item[method]
        
        # If no operations left, mark path for removal
        if not any(key.lower() in ['get', 'post', 'put', 'delete', 'patch', 'head', 'options', 'trace'] 
                  for key in path_item.keys()):
            paths_to_remove.append(path)
    
    # Remove empty paths
    for path in paths_to_remove:
        del fixed_spec['paths'][path]
    
    print(f"[INFO] Schema validation complete. Kept {len(fixed_spec['paths'])} paths.")
    return fixed_spec

class LoggingFastMCP(FastMCP):
    """FastMCP with enhanced logging and error handling"""
    
    async def handle_tool_call(self, tool_name: str, parameters: dict, *args, **kwargs) -> Any:
        print(f"[MCP][TOOL CALL] {tool_name} called with parameters: {parameters}")
        try:
            result = await super().handle_tool_call(tool_name, parameters, *args, **kwargs)
            print(f"[MCP][TOOL SUCCESS] {tool_name} completed successfully")
            return result
        except Exception as e:
            print(f"[MCP][TOOL ERROR] {tool_name} failed: {e}")
            raise

def build_http_client(base_url: str, email: str | None = None, token: str | None = None) -> httpx.AsyncClient:
    """Build an httpx AsyncClient with optional Basic auth for Jira."""
    headers = {
        "Accept": "application/json", 
        "User-Agent": "jira-openapi-mcp/1.0",
        "Content-Type": "application/json"
    }
    
    if email and token:
        return httpx.AsyncClient(
            base_url=base_url.rstrip("/"), 
            auth=(email, token), 
            headers=headers, 
            timeout=30.0
        )
    return httpx.AsyncClient(
        base_url=base_url.rstrip("/"), 
        headers=headers, 
        timeout=30.0
    )

def build_mcp_from_openapi() -> LoggingFastMCP:
    """Build MCP server from OpenAPI spec with validation and filtering"""
    
    OPENAPI_PATH = "./openapi.json"
    JIRA_BASE_URL = "https://raosupriya350.atlassian.net"
    EMAIL = "raosupriya350@gmail.com"
    API_TOKEN = "ATATT3xFfGF0N1Q5DpSHnjBLJo5ldTTnAtDyVmhQTo_c44m5X-CWG2Kb0DEdgE_Wg1tTkUgqHY_25TlEJa__OzBCI_yXO_yLZQA-kvY9frz7VWVORMGbIshU8hqZXWoMrP7Tlddm9TGLiKfq_ope4RVZFfdltFHYg9AtsS3VD4kF5sZ-mu4n6d4=9B5BBEA8"

    # Load and validate OpenAPI spec
    try:
        with open(OPENAPI_PATH, "r", encoding="utf-8") as f:
            raw_spec = json.load(f)
        print(f"[INFO] Loaded OpenAPI spec with {len(raw_spec.get('paths', {}))} paths")
    except Exception as e:
        raise RuntimeError(f"Failed to load OpenAPI spec from {OPENAPI_PATH}: {e}")

    # Validate and fix the schema
    try:
        openapi_spec = validate_and_fix_openapi_schema(raw_spec)
        print("[INFO] OpenAPI schema validation and fixes completed")
    except Exception as e:
        raise RuntimeError(f"Failed to validate OpenAPI schema: {e}")

    # Build HTTP client
    client = build_http_client(JIRA_BASE_URL, email=EMAIL, token=API_TOKEN)

    # Define route maps to exclude problematic endpoints
    route_maps = [
        # Exclude admin and internal endpoints that might cause issues
        RouteMap(pattern=r"^/rest/api/.*/admin/.*", mcp_type=MCPType.EXCLUDE),
        RouteMap(pattern=r"^/rest/api/.*/internal/.*", mcp_type=MCPType.EXCLUDE),
        RouteMap(tags={"internal", "admin"}, mcp_type=MCPType.EXCLUDE),
        
        # Exclude endpoints known to cause schema issues
        RouteMap(pattern=r"^/rest/api/.*/recent$", mcp_type=MCPType.EXCLUDE),  # getRecent endpoint
        RouteMap(pattern=r"^/rest/api/.*/search/.*", mcp_type=MCPType.EXCLUDE),  # Complex search endpoints
        
        # Include core JIRA operations as tools
        RouteMap(pattern=r"^/rest/api/.*/project.*", mcp_type=MCPType.TOOL),
        RouteMap(pattern=r"^/rest/api/.*/issue.*", mcp_type=MCPType.TOOL),
        RouteMap(pattern=r"^/rest/api/.*/user.*", mcp_type=MCPType.TOOL),
        RouteMap(pattern=r"^/rest/api/.*/priority.*", mcp_type=MCPType.TOOL),
        RouteMap(pattern=r"^/rest/api/.*/status.*", mcp_type=MCPType.TOOL),
        RouteMap(pattern=r"^/rest/api/.*/issuetype.*", mcp_type=MCPType.TOOL),
        
        # Default: exclude everything else to be safe
        RouteMap(pattern=r".*", mcp_type=MCPType.EXCLUDE),
    ]

    try:
        mcp = LoggingFastMCP.from_openapi(
            openapi_spec=openapi_spec,
            client=client,
            name="jira-openapi-mcp",
            route_maps=route_maps,
        )
        print("[INFO] MCP server created successfully")
        return mcp
    except Exception as e:
        raise RuntimeError(f"Failed to create MCP server: {e}")

def pretty_print_component(route: HTTPRoute, component) -> None:
    """Pretty print component information"""
    comp_type = type(component).__name__
    name = getattr(component, "name", getattr(component, "operation_id", None)) or getattr(component, "key", "<no-name>")
    desc = getattr(component, "description", "") or getattr(component, "__doc__", "")
    
    print(f"- {name}  ({comp_type})")
    print(f"    http: {route.method} {route.path}")
    if desc:
        print(f"    desc: {desc[:200].strip()}{'...' if len(desc) > 200 else ''}")

async def list_and_print_components(mcp: LoggingFastMCP) -> None:
    """List and print all available MCP components"""
    try:
        tm = mcp.tool_manager
        components = tm.list_tools()
        
        print("\nMCP components discovered:\n")
        for comp in components:
            route = getattr(comp, "_route", None)
            if route is None:
                name = getattr(comp, "name", getattr(comp, "key", "<no-name>"))
                desc = getattr(comp, "description", "")
                print(f"- {name}: {desc[:200]}")
            else:
                pretty_print_component(route, comp)
        
        print(f"\nTotal components: {len(components)}")
        
        if len(components) == 0:
            print("[WARN] No tools were generated! Check your route_maps and OpenAPI spec.")
            
    except Exception as e:
        print(f"[WARN] Error while listing components: {e}")

def main():
    """Main entry point"""
    try:
        print("[INFO] Building MCP server from OpenAPI specification...")
        mcp = build_mcp_from_openapi()
        
        print("[INFO] Listing available components...")
        try:
            asyncio.run(list_and_print_components(mcp))
        except Exception as e:
            print(f"[WARN] Could not list components: {e}")

        print("[MCP] Starting MCP server (transport='sse')")
        print("[MCP] Server will be available at http://localhost:8000/sse")
        print("[MCP] Use Inspector UI to explore tools: npx @modelcontextprotocol/inspector uv run server.py")
        
        mcp.run(transport="sse")
        
    except Exception as e:
        print(f"[ERROR] Failed to start MCP server: {e}")
        raise

if __name__ == "__main__":
    main()