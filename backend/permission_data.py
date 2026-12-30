
# -----------------------------------------
# PERMISSIONWISE
# ANDROID PERMISSION KNOWLEDGE BASE
# -----------------------------------------

PERMISSIONS = {

    "CAMERA": {
        "name": "Camera",
        "category": "Device Hardware",
        "description": "Allows an app to access the device camera.",
        "possible_use": "Taking photos, recording videos or scanning QR codes.",
        "privacy_concern": "Camera access may expose visual information about the user and their surroundings.",
        "user_advice": "Check whether camera access is necessary for the app's main features.",
        "protection_level": "dangerous",
        "introduced_api": 1,
        "source": "https://developer.android.com/reference/android/Manifest.permission#CAMERA"
    },

    "RECORD_AUDIO": {
        "name": "Microphone",
        "category": "Device Hardware",
        "description": "Allows an app to capture audio using the device microphone.",
        "possible_use": "Voice messages, calls, voice search or audio recording.",
        "privacy_concern": "Audio can contain conversations and other sensitive information.",
        "user_advice": "Allow microphone access only when it is needed.",
        "protection_level": "dangerous",
        "introduced_api": 1,
        "source": "https://developer.android.com/reference/android/Manifest.permission#RECORD_AUDIO"
    },

    "ACCESS_FINE_LOCATION": {
        "name": "Precise Location",
        "category": "Location",
        "description": "Allows an app to request precise device location.",
        "possible_use": "Navigation, maps or location-based services.",
        "privacy_concern": "Precise location can reveal where a person lives, works or travels.",
        "user_advice": "Check whether approximate location would be sufficient.",
        "protection_level": "dangerous",
        "introduced_api": 1,
        "source": "https://developer.android.com/reference/android/Manifest.permission#ACCESS_FINE_LOCATION"
    },

    "ACCESS_COARSE_LOCATION": {
        "name": "Approximate Location",
        "category": "Location",
        "description": "Allows an app to request approximate device location.",
        "possible_use": "Local weather, nearby services or regional recommendations.",
        "privacy_concern": "Location information can still reveal patterns about a person's movements.",
        "user_advice": "Consider whether the app genuinely needs location access.",
        "protection_level": "dangerous",
        "introduced_api": 1,
        "source": "https://developer.android.com/reference/android/Manifest.permission#ACCESS_COARSE_LOCATION"
    },

    "READ_CONTACTS": {
        "name": "Read Contacts",
        "category": "Personal Information",
        "description": "Allows an app to read contacts stored on the device.",
        "possible_use": "Finding friends, sharing content or contact synchronisation.",
        "privacy_concern": "Contacts may contain names, phone numbers and other personal information about you and others.",
        "user_advice": "Check whether contact access is essential to the feature you want to use.",
        "protection_level": "dangerous",
        "introduced_api": 1,
        "source": "https://developer.android.com/reference/android/Manifest.permission#READ_CONTACTS"
    },

    "BLUETOOTH_SCAN": {
        "name": "Bluetooth Scan",
        "category": "Nearby Devices",
        "description": "Allows an app to discover nearby Bluetooth devices.",
        "possible_use": "Finding smartwatches, headphones and other nearby devices.",
        "privacy_concern": "Nearby device discovery can reveal information about the user's surroundings. In some circumstances, Bluetooth scanning can also reveal location.",
        "user_advice": "Check whether nearby device discovery is necessary for the app.",
        "introduced_api": 31,
        "protection_level": "dangerous",
        "source": "https://developer.android.com/reference/android/Manifest.permission#BLUETOOTH_SCAN"
    },

    "BLUETOOTH_CONNECT": {
        "name": "Bluetooth Connect",
        "category": "Nearby Devices",
        "description": "Allows an app to connect to paired Bluetooth devices.",
        "possible_use": "Connecting to headphones, speakers and wearable devices.",
        "privacy_concern": "Bluetooth interactions may expose information about connected devices.",
        "user_advice": "Check which connected devices the app needs to communicate with.",
        "introduced_api": 31,
        "protection_level": "dangerous",
        "source": "https://developer.android.com/reference/android/Manifest.permission#BLUETOOTH_CONNECT"
    },

    "BLUETOOTH_ADVERTISE": {
        "name": "Bluetooth Advertise",
        "category": "Nearby Devices",
        "description": "Allows an app to make the device discoverable to nearby Bluetooth devices.",
        "possible_use": "Broadcasting the device's presence to nearby devices.",
        "privacy_concern": "Making a device discoverable may expose its presence to nearby devices.",
        "user_advice": "Check whether the app genuinely needs to make your device discoverable.",
        "introduced_api": 31,
        "protection_level": "dangerous",
        "source": "https://developer.android.com/reference/android/Manifest.permission#BLUETOOTH_ADVERTISE"
    },

    "READ_CALENDAR": {
        "name": "Read Calendar",
        "category": "Personal Information",
        "description": "Allows an app to read calendar data.",
        "possible_use": "Displaying events, scheduling meetings and managing appointments.",
        "privacy_concern": "Calendar entries may reveal personal schedules, meetings and activities.",
        "user_advice": "Check whether calendar access is necessary for the app's features.",
        "introduced_api": 1,
        "protection_level": "dangerous",
        "source": "https://developer.android.com/reference/android/Manifest.permission#READ_CALENDAR"
    },

    "READ_PHONE_STATE": {
        "name": "Read Phone State",
        "category": "Phone Information",
        "description": "Allows an app to read certain phone state and cellular network information.",
        "possible_use": "Telephony-related features and understanding phone connectivity.",
        "privacy_concern": "Some phone-state information may reveal details about device usage and connectivity.",
        "user_advice": "Check why the application needs access to phone-state information.",
        "introduced_api": 1,
        "protection_level": "dangerous",
        "source": "https://developer.android.com/reference/android/Manifest.permission#READ_PHONE_STATE"
    },

    "POST_NOTIFICATIONS": {
        "name": "Post Notifications",
        "category": "Notifications",
        "description": "Allows an app to request permission to send non-exempt notifications on Android 13 and later.",
        "possible_use": "Sending messages, reminders, alerts and updates.",
        "privacy_concern": "Notifications may reveal sensitive information on the lock screen or notification panel.",
        "user_advice": "Consider whether the app's notifications are useful and appropriate.",
        "introduced_api": 33,
        "protection_level": "dangerous",
        "source": "https://developer.android.com/reference/android/Manifest.permission#POST_NOTIFICATIONS"
    },

    "READ_MEDIA_IMAGES": {
        "name": "Read Media Images",
        "category": "Photos and Media",
        "description": "Allows an app to read image files from shared storage.",
        "possible_use": "Selecting, displaying and processing photos.",
        "privacy_concern": "Images may contain personal, sensitive or identifying information.",
        "user_advice": "Consider whether selecting specific photos through the photo picker is sufficient.",
        "introduced_api": 33,
        "protection_level": "dangerous",
        "source": "https://developer.android.com/reference/android/Manifest.permission#READ_MEDIA_IMAGES"
    },

    "READ_MEDIA_VIDEO": {
        "name": "Read Media Video",
        "category": "Photos and Media",
        "description": "Allows an app to read video files from shared storage.",
        "possible_use": "Selecting, displaying and editing videos.",
        "privacy_concern": "Videos may contain personal activities, people and location-related information.",
        "user_advice": "Check whether the app needs broad video access or only selected videos.",
        "introduced_api": 33,
        "protection_level": "dangerous",
        "source": "https://developer.android.com/reference/android/Manifest.permission#READ_MEDIA_VIDEO"
    },

    "READ_MEDIA_VISUAL_USER_SELECTED": {
        "name": "Read Selected Media",
        "category": "Photos and Media",
        "description": "Allows an app to access photos and videos specifically selected by the user.",
        "possible_use": "Uploading selected photos or videos without requiring broad media access.",
        "privacy_concern": "Selected media may still contain personal or sensitive information.",
        "user_advice": "Prefer granting access only to the photos and videos needed by the app.",
        "introduced_api": 34,
        "protection_level": "dangerous",
        "source": "https://developer.android.com/reference/android/Manifest.permission#READ_MEDIA_VISUAL_USER_SELECTED"
    }

}


# -----------------------------------------
# PERMISSION RETRIEVAL
# -----------------------------------------

ANDROID_PREFIX = "ANDROID.PERMISSION."


def normalise_name(permission_name):
    """Upper-case short form. Only the android.permission. prefix is removed,
    so a custom permission such as com.example.permission.CAMERA stays unknown."""

    return permission_name.strip().upper().removeprefix(ANDROID_PREFIX)


def get_permission(permission_name):

    permission_name = normalise_name(permission_name)

    return PERMISSIONS.get(permission_name)


# -----------------------------------------
# PERMISSION LIST ANALYSIS
# -----------------------------------------

def analyse_permissions(permission_list):

    results = []
    unknown_permissions = []
    duplicate_permissions = []
    seen_permissions = set()

    for permission_name in permission_list:

        permission_name = normalise_name(permission_name)

        if not permission_name:
            continue

        if permission_name in seen_permissions:
            duplicate_permissions.append(permission_name)
            continue

        seen_permissions.add(permission_name)

        permission = get_permission(permission_name)

        if permission is not None:
            results.append(permission)

        else:
            unknown_permissions.append(permission_name)

    return results, unknown_permissions, duplicate_permissions


# -----------------------------------------
# PRIVACY RISK ASSESSMENT MODULE
# -----------------------------------------

RISK_PROFILES = {

    "CAMERA": {
        "risk_level": "High",
        "sensitivity": "Visual Information",
        "reason": "Camera access can expose images and videos of the user and their surroundings."
    },

    "RECORD_AUDIO": {
        "risk_level": "High",
        "sensitivity": "Audio Information",
        "reason": "Microphone access can expose conversations and other private audio."
    },

    "ACCESS_FINE_LOCATION": {
        "risk_level": "High",
        "sensitivity": "Precise Location",
        "reason": "Precise location can reveal a user's movements, home and workplace."
    },

    "ACCESS_COARSE_LOCATION": {
        "risk_level": "Moderate",
        "sensitivity": "Approximate Location",
        "reason": "Approximate location can still reveal general movement patterns and frequently visited areas."
    },

    "READ_CONTACTS": {
        "risk_level": "High",
        "sensitivity": "Personal Information",
        "reason": "Contact access can expose names, phone numbers and information about other people."
    },

    "BLUETOOTH_SCAN": {
        "risk_level": "Moderate",
        "sensitivity": "Nearby Device Information",
        "reason": "Bluetooth scanning can reveal nearby devices and, in some circumstances, information about location."
    },

    "BLUETOOTH_CONNECT": {
        "risk_level": "Moderate",
        "sensitivity": "Device Information",
        "reason": "Connecting to Bluetooth devices can expose information about connected devices and interactions."
    },

    "BLUETOOTH_ADVERTISE": {
        "risk_level": "Moderate",
        "sensitivity": "Device Visibility",
        "reason": "Making a device discoverable can reveal its presence to nearby devices."
    },

    "READ_CALENDAR": {
        "risk_level": "High",
        "sensitivity": "Personal Schedule",
        "reason": "Calendar access can reveal meetings, appointments, routines and personal activities."
    },

    "READ_PHONE_STATE": {
        "risk_level": "Moderate",
        "sensitivity": "Phone Information",
        "reason": "Phone-state access can expose certain device and cellular network information."
    },

    "POST_NOTIFICATIONS": {
        "risk_level": "Moderate",
        "sensitivity": "Notification Information",
        "reason": "Notifications can expose private messages and information on the lock screen."
    },

    "READ_MEDIA_IMAGES": {
        "risk_level": "High",
        "sensitivity": "Personal Photos",
        "reason": "Broad image access can expose personal photographs and potentially sensitive visual information."
    },

    "READ_MEDIA_VIDEO": {
        "risk_level": "High",
        "sensitivity": "Personal Videos",
        "reason": "Broad video access can expose personal activities, people and location-related information."
    },

    "READ_MEDIA_VISUAL_USER_SELECTED": {
        "risk_level": "Moderate",
        "sensitivity": "User-Selected Media",
        "reason": "Selected photos and videos can still contain sensitive personal information, but access is limited to user-selected media."
    }

}


# -----------------------------------------
# APP CATEGORY PERMISSION EXPECTATIONS
# -----------------------------------------

APP_PERMISSION_EXPECTATIONS = {

    "photography": {
        "CAMERA",
        "RECORD_AUDIO",
        "READ_MEDIA_IMAGES",
        "READ_MEDIA_VIDEO"
    },

    "messaging": {
        "CAMERA",
        "RECORD_AUDIO",
        "READ_CONTACTS",
        "POST_NOTIFICATIONS",
        "READ_MEDIA_IMAGES"
    },

    "navigation": {
        "ACCESS_FINE_LOCATION",
        "ACCESS_COARSE_LOCATION"
    },

    "gallery": {
        "READ_MEDIA_IMAGES",
        "READ_MEDIA_VIDEO",
        "READ_MEDIA_VISUAL_USER_SELECTED"
    },

    "calculator": set()

}


# -----------------------------------------
# INDIVIDUAL AND CONTEXTUAL RISK ASSESSMENT
# -----------------------------------------

def assess_permission_risk(permission_name, app_category=None):

    permission_name = normalise_name(permission_name)

    permission = get_permission(permission_name)

    if permission is None:

        return {
            "permission": permission_name,
            "status": "Unknown",
            "message": "Permission not found in the knowledge base."
        }

    risk_profile = RISK_PROFILES.get(permission_name)

    if risk_profile is None:

        return {
            "permission": permission_name,
            "status": "Not Assessed",
            "message": "Risk assessment is not available for this permission."
        }

    result = {
        "permission": permission_name,
        "name": permission["name"],
        "risk_level": risk_profile["risk_level"],
        "sensitivity": risk_profile["sensitivity"],
        "reason": risk_profile["reason"],
        "protection_level": permission.get("protection_level"),
        "introduced_api": permission.get("introduced_api"),
        "source": permission.get("source")
    }

    # App context analysis

    if app_category is None or not app_category.strip():

        result["context_status"] = "Not Provided"

        result["context_message"] = (
            "App category was not provided. "
            "Only the general permission risk was assessed."
        )

    else:

        app_category = app_category.strip().lower()

        expected_permissions = APP_PERMISSION_EXPECTATIONS.get(
            app_category
        )

        if expected_permissions is None:

            result["context_status"] = "Unknown Category"

            result["context_message"] = (
                "This app category is not available in the current knowledge base."
            )

        elif permission_name in expected_permissions:

            result["context_status"] = "Expected"

            result["context_message"] = (
                "This permission is commonly relevant to this app category."
            )

        else:

            result["context_status"] = "Unexpected"

            result["context_message"] = (
                "This permission is not currently listed as commonly "
                "relevant to this app category. Further investigation is recommended."
            )

    # Evidence and explanation

    result["assessment_method"] = (
        "Rule-based comparison with the app category "
        "permission expectations."
    )

    result["evidence_source"] = permission.get("source")

    result["evidence_scope"] = (
        "The official Android documentation provides information "
        "about the permission. The app-category relevance is based "
        "on PermissionWise prototype rules, not an official Android "
        "recommendation."
    )

    result["uncertainty"] = (
        "This assessment identifies potential concerns. "
        "It does not establish actual permission usage or malicious intent."
    )

    return result


# -----------------------------------------
# STRUCTURED EVIDENCE RETRIEVAL
# -----------------------------------------

def get_permission_evidence(permission_name):

    permission_name = normalise_name(permission_name)

    permission = get_permission(permission_name)

    if permission is None:

        return {
            "status": "Unknown",
            "message": "No evidence available for this permission."
        }

    source = permission.get("source")

    return {

        "permission": permission_name,

        "status": "Available" if source else "Missing",

        "official_source": source,

        "source_type": "Official Android Documentation",

        "documented_permission": permission["name"],

        "documentation_scope": (
            "The Android documentation is the reference for "
            "understanding this permission and its platform behaviour."
        ),

        "assessment_source": "PermissionWise",

        "assessment_scope": (
            "Privacy risk ratings and app-category relevance "
            "are generated using PermissionWise rules."
        ),

        "limitation": (
            "The documentation reference does not independently "
            "prove that an app accesses or misuses user data."
        )

    }


# -----------------------------------------
# PERMISSION COMBINATION ANALYSIS ENGINE
# -----------------------------------------

PERMISSION_COMBINATIONS = [

    {
        "required_permissions": {
            "CAMERA",
            "RECORD_AUDIO"
        },

        "title": "Audio-Visual Information Exposure",

        "exposure_level": "Increased",

        "explanation": (
            "Camera and microphone permissions together "
            "can provide access to both visual and audio information."
        ),

        "privacy_impact": (
            "Photos, videos and audio recordings may reveal "
            "personal activities, conversations and surroundings."
        )
    },

    {
        "required_permissions": {
            "ACCESS_FINE_LOCATION",
            "READ_CONTACTS"
        },

        "title": "Location and Personal Identity Exposure",

        "exposure_level": "Increased",

        "explanation": (
            "Precise location and contact access together "
            "can expose movement information alongside personal identities."
        ),

        "privacy_impact": (
            "Location patterns and contact information are "
            "sensitive data that may become more revealing when considered together."
        )
    },

    {
        "required_permissions": {
            "CAMERA",
            "ACCESS_FINE_LOCATION"
        },

        "title": "Visual and Location Information Exposure",

        "exposure_level": "Increased",

        "explanation": (
            "Camera and precise location access together "
            "can expose visual information alongside location data."
        ),

        "privacy_impact": (
            "Images and location information may together reveal "
            "details about places visited and personal activities."
        )
    },

    {
        "required_permissions": {
            "BLUETOOTH_SCAN",
            "ACCESS_FINE_LOCATION"
        },

        "title": "Location and Nearby Device Exposure",

        "exposure_level": "Increased",

        "explanation": (
            "Precise location and nearby Bluetooth scanning "
            "can provide complementary information about a user's surroundings."
        ),

        "privacy_impact": (
            "Location and nearby device information may together "
            "reveal patterns about places and devices around the user."
        )
    },

    {
        "required_permissions": {
            "READ_MEDIA_IMAGES",
            "READ_MEDIA_VIDEO"
        },

        "title": "Broad Visual Media Access",

        "exposure_level": "Increased",

        "explanation": (
            "Image and video permissions together can provide "
            "access to multiple types of personal visual media."
        ),

        "privacy_impact": (
            "Photos and videos may contain personal activities, "
            "identifiable people and sensitive information."
        )
    }

]


# -----------------------------------------
# PERMISSION COMBINATION ANALYSIS FUNCTION
# -----------------------------------------

def analyse_permission_combinations(permission_list):

    # Normalise permission names

    submitted_permissions = {
        normalise_name(name)
        for name in permission_list
        if isinstance(name, str) and name.strip()
    }

    # Store matching combination results

    detected_combinations = []

    # Check each predefined combination

    for combination in PERMISSION_COMBINATIONS:

        required = combination["required_permissions"]

        # Check whether all required permissions are present

        if required.issubset(submitted_permissions):

            detected_combinations.append({

                "title": combination["title"],

                "matched_permissions": sorted(required),

                "exposure_level": combination["exposure_level"],

                "explanation": combination["explanation"],

                "privacy_impact": combination["privacy_impact"]

            })

    # Always return a list, even when no combination is detected

    return detected_combinations


# -----------------------------------------
# APP VERSION PERMISSION COMPARISON ENGINE
# -----------------------------------------

def compare_app_versions(version_1_permissions, version_2_permissions):

    # Normalise permission names

    version_1 = {
        normalise_name(name)
        for name in version_1_permissions
        if isinstance(name, str) and name.strip()
    }

    version_2 = {
        normalise_name(name)
        for name in version_2_permissions
        if isinstance(name, str) and name.strip()
    }

    # Identify permission changes

    added_permissions = version_2 - version_1

    removed_permissions = version_1 - version_2

    unchanged_permissions = version_1 & version_2

    # Retrieve permission information

    def get_permission_details(permission_names):

        details = []

        for name in sorted(permission_names):

            permission = get_permission(name)
            risk = RISK_PROFILES.get(name)

            if permission is None:

                details.append({
                    "permission": name,
                    "name": name,
                    "status": "Unknown",
                    "message": (
                        "Permission is not currently available "
                        "in the PermissionWise knowledge base."
                    )
                })

            else:

                details.append({

                    "permission": name,

                    "name": permission["name"],

                    "category": permission["category"],

                    "description": permission["description"],

                    "risk_level": (
                        risk["risk_level"] if risk else "Not Assessed"
                    ),

                    "privacy_concern": permission["privacy_concern"],

                    "source": permission.get("source")

                })

        return details

    # Construct comparison result

    comparison_result = {

        "status": "Success",

        "comparison_type": "Android Permission Comparison",

        "version_1_permissions": sorted(version_1),

        "version_2_permissions": sorted(version_2),

        "added_permissions": sorted(added_permissions),

        "removed_permissions": sorted(removed_permissions),

        "unchanged_permissions": sorted(unchanged_permissions),

        "added_permission_details": get_permission_details(
            added_permissions
        ),

        "removed_permission_details": get_permission_details(
            removed_permissions
        ),

        "unchanged_permission_details": get_permission_details(
            unchanged_permissions
        ),

        "summary": {

            "total_version_1": len(version_1),

            "total_version_2": len(version_2),

            "total_added": len(added_permissions),

            "total_removed": len(removed_permissions),

            "total_unchanged": len(unchanged_permissions)

        },

        "uncertainty": (
            "A permission being added or removed does not establish "
            "malicious intent or actual access to user data. "
            "Further investigation may be required."
        )

    }

    return comparison_result
