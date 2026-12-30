
# -----------------------------------------
# PERMISSIONWISE
# FASTAPI BACKEND APPLICATION
# -----------------------------------------

import os
from typing import Annotated, List, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, StringConstraints

# -----------------------------------------
# IMPORT PERMISSION ANALYSIS ENGINE
# -----------------------------------------

try:
    from .limits import RequestLimitMiddleware
    from .permission_data import (
        normalise_name,
        PERMISSIONS,
        analyse_permissions,
        get_permission,
        assess_permission_risk,
        analyse_permission_combinations,
        get_permission_evidence,
        compare_app_versions
    )

except ImportError:
    from limits import RequestLimitMiddleware
    from permission_data import (
        normalise_name,
        PERMISSIONS,
        analyse_permissions,
        get_permission,
        assess_permission_risk,
        analyse_permission_combinations,
        get_permission_evidence,
        compare_app_versions
    )


# -----------------------------------------
# FASTAPI APPLICATION
# -----------------------------------------

app = FastAPI(
    title="PermissionWise API",
    description=(
        "An evidence-linked Android privacy assistant "
        "that explains permissions, assesses privacy risks "
        "and compares app versions."
    ),
    version="1.0.0"
)

app.add_middleware(
    RequestLimitMiddleware,
    max_body_bytes=64 * 1024,
    requests_per_minute=int(os.getenv("RATE_LIMIT_PER_MINUTE", "60"))
)

# Input limits, well above what one app's manifest normally needs
Name = Annotated[str, StringConstraints(max_length=256)]
PermissionList = Annotated[List[Name], Field(max_length=500)]


# -----------------------------------------
# REQUEST MODELS
# -----------------------------------------

class PermissionAnalysisRequest(BaseModel):

    permission_list: PermissionList = Field(default_factory=list)

    app_category: Optional[Name] = None


class RiskAssessmentRequest(BaseModel):

    permission_name: Name

    app_category: Optional[Name] = None


class VersionComparisonRequest(BaseModel):

    version_1_permissions: PermissionList = Field(
        default_factory=list
    )

    version_2_permissions: PermissionList = Field(
        default_factory=list
    )


# -----------------------------------------
# ROOT ENDPOINT
# -----------------------------------------

@app.get("/")
def home():

    return {
        "project": "PermissionWise",

        "message": "Welcome to PermissionWise API",

        "tagline": "See what changed. Know what it means.",

        "status": "Running",

        "version": "1.0.0"
    }


# -----------------------------------------
# API HEALTH CHECK
# -----------------------------------------

@app.get("/health")
def health_check():

    return {
        "status": "Healthy",

        "service": "PermissionWise API",

        "permission_count": len(PERMISSIONS)
    }


# -----------------------------------------
# GET ALL PERMISSIONS
# -----------------------------------------

@app.get("/permissions")
def get_all_permissions():

    return {
        "total_permissions": len(PERMISSIONS),

        "permissions": PERMISSIONS
    }


# -----------------------------------------
# GET INDIVIDUAL PERMISSION
# -----------------------------------------

@app.get("/permissions/{permission_name}")
def get_single_permission(permission_name: str):

    permission = get_permission(permission_name)

    if permission is None:

        raise HTTPException(
            status_code=404,
            detail="Permission not found in PermissionWise knowledge base."
        )

    return {
        "status": "Success",

        "permission": normalise_name(permission_name),

        "details": permission
    }


# -----------------------------------------
# COMPLETE PERMISSION ANALYSIS
# -----------------------------------------

@app.post("/analyse")
def analyse_app_permissions(request: PermissionAnalysisRequest):

    permission_list = request.permission_list

    app_category = request.app_category

    # Analyse submitted permissions

    results, unknown_permissions, duplicate_permissions = (
        analyse_permissions(permission_list)
    )

    # Individual risk assessments

    risk_assessments = []

    # Evidence retrieval

    evidence_results = []

    # Avoid repeating detailed analysis for duplicates

    displayed_permissions = set()

    for permission_name in permission_list:

        if not isinstance(permission_name, str):
            continue

        permission_name = normalise_name(permission_name)

        if not permission_name or permission_name in displayed_permissions:
            continue

        displayed_permissions.add(permission_name)

        permission = get_permission(permission_name)

        if permission is None:
            continue

        # Risk assessment

        risk = assess_permission_risk(
            permission_name,
            app_category
        )

        risk_assessments.append(risk)

        # Evidence retrieval

        evidence = get_permission_evidence(
            permission_name
        )

        evidence_results.append(evidence)

    # Combination analysis

    combination_results = analyse_permission_combinations(
        permission_list
    )

    # Construct response

    return {

        "status": "Success",

        "project": "PermissionWise",

        "analysis_summary": {

            "total_submitted": len([
                name for name in permission_list
                if isinstance(name, str) and name.strip()
            ]),

            "recognised": len(results),

            "unknown": len(unknown_permissions),

            "duplicates": len(duplicate_permissions),

            "app_category": app_category

        },

        "recognised_permissions": results,

        "unknown_permissions": unknown_permissions,

        "duplicate_permissions": duplicate_permissions,

        "risk_assessments": risk_assessments,

        "evidence": evidence_results,

        "combination_analysis": combination_results,

        "uncertainty": (
            "These findings indicate potential privacy exposure. "
            "They do not prove actual data access, malicious intent "
            "or misuse of user information."
        )

    }


# -----------------------------------------
# INDIVIDUAL PRIVACY RISK ENDPOINT
# -----------------------------------------

@app.post("/risk")
def assess_single_permission_risk(
    request: RiskAssessmentRequest
):

    result = assess_permission_risk(
        request.permission_name,
        request.app_category
    )

    return {
        "status": "Success",

        "risk_assessment": result
    }


# -----------------------------------------
# PERMISSION EVIDENCE ENDPOINT
# -----------------------------------------

@app.get("/evidence/{permission_name}")
def retrieve_permission_evidence(permission_name: str):

    permission = get_permission(permission_name)

    if permission is None:

        raise HTTPException(
            status_code=404,
            detail="Permission not found in PermissionWise knowledge base."
        )

    evidence = get_permission_evidence(
        permission_name
    )

    return {
        "status": "Success",

        "evidence": evidence
    }


# -----------------------------------------
# PERMISSION VERSION COMPARISON
# -----------------------------------------

@app.post("/compare")
def compare_versions(request: VersionComparisonRequest):

    result = compare_app_versions(
        request.version_1_permissions,
        request.version_2_permissions
    )

    return result


# -----------------------------------------
# APPLICATION INFORMATION
# -----------------------------------------

@app.get("/about")
def about_permissionwise():

    return {

        "project": "PermissionWise",

        "tagline": "See what changed. Know what it means.",

        "purpose": (
            "An Android privacy assistant that explains "
            "permissions, identifies potential privacy concerns "
            "and compares application versions."
        ),

        "features": [

            "Permission Explanation",

            "Contextual Privacy Risk Assessment",

            "Permission Combination Analysis",

            "Evidence-linked Explanations",

            "App Version Permission Comparison"

        ],

        "supported_languages": [
            "English"
        ]

    }
