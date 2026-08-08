APP_DATA = {

    "strava": {

        "name": "Strava",

        "location": {
            "score": 3,
            "evidence": (
                "Strava states that it collects or infers location "
                "information when users use its services. GPS-based "
                "activity tracking, routes, and related features can "
                "require precise location information."
            ),
            "reason": (
                "Precise location data can reveal exercise routes, "
                "frequently visited locations, and behavioral patterns."
            ),
            "source": "https://www.strava.com/legal/privacy"
        },

        "activity": {
            "score": 3,
            "evidence": (
                "Strava states that it collects Activity Data including "
                "dates, times, distance, speed, pace, power, cadence, "
                "and geolocation information. Health information such "
                "as heart rate may also be provided by users."
            ),
            "reason": (
                "Detailed and repeated activity records can reveal "
                "exercise habits, routines, performance patterns, "
                "and potentially sensitive health-related information."
            ),
            "source": "https://www.strava.com/legal/privacy"
        },

        "personal_data": {
            "score": 2,
            "evidence": (
                "Strava states that it collects account information "
                "such as name, email address, phone number, date of "
                "birth, gender, username, and password. Profile "
                "information may also include fitness-related information."
            ),
            "reason": (
                "Identifying information becomes more sensitive when "
                "combined with activity and location information."
            ),
            "source": "https://www.strava.com/legal/privacy"
        },

        "third_party_sharing": {
            "score": 2,
            "evidence": (
                "Strava describes sharing information with service "
                "providers and circumstances where users can connect "
                "their information with third-party applications, "
                "plugins, websites, and integrated services."
            ),
            "reason": (
                "Third-party processing can increase the number of "
                "organizations that may handle user information."
            ),
            "source": "https://www.strava.com/legal/privacy"
        },

        "data_retention": {
            "score": 2,
            "evidence": (
                "Strava states that information associated with an "
                "account may generally be retained until the user "
                "deletes it or Strava no longer needs it. Strava "
                "also describes a period for deleting information "
                "after an account is deleted."
            ),
            "reason": (
                "Information retained over time can continue to "
                "represent potential privacy exposure if an account "
                "or system is compromised."
            ),
            "source": "https://www.strava.com/legal/privacy"
        },

        "user_control": {
            "score": 1,
            "evidence": (
                "Strava provides privacy controls that allow users "
                "to manage aspects of their information. Users may "
                "have options to access, correct, restrict, or delete "
                "personal information and adjust privacy settings."
            ),
            "reason": (
                "Meaningful privacy controls can reduce risk by "
                "allowing users to manage visibility and sharing."
            ),
            "source": "https://www.strava.com/legal/privacy"
        }
    },


    "garmin": {

        "name": "Garmin",

        "location": {
            "score": 3,
            "evidence": (
                "Garmin states that it processes location information "
                "from devices and services. Location-based activity "
                "data can include tracks, routes, timestamps, elevation, "
                "speed, and distance."
            ),
            "reason": (
                "Location and route information can reveal where "
                "someone exercises, frequently visited places, "
                "travel patterns, and potentially sensitive routines."
            ),
            "source": "https://www.garmin.com/en-US/privacy/outdoor/policy/"
        },

        "activity": {
            "score": 3,
            "evidence": (
                "Garmin states that users can upload or sync data "
                "collected by device sensors. Activity information "
                "can include location, timestamps, tracks, elevation, "
                "speed, and distance."
            ),
            "reason": (
                "Repeated fitness and activity information can reveal "
                "exercise habits, routines, performance patterns, "
                "and behavioral information."
            ),
            "source": "https://www.garmin.com/en-US/privacy/outdoor/policy/"
        },

        "personal_data": {
            "score": 2,
            "evidence": (
                "Garmin identifies categories of personal information "
                "including account information, device information, "
                "internet activity information, geolocation information, "
                "and health-related information."
            ),
            "reason": (
                "Identifying information becomes more sensitive when "
                "combined with fitness, health, activity, and location data."
            ),
            "source": "https://www.garmin.com/en-US/privacy/ccpa/policy/"
        },

        "third_party_sharing": {
            "score": 2,
            "evidence": (
                "Garmin states that it shares personal data with "
                "third-party service providers for purposes including "
                "analytics, hosting, communications, and other services. "
                "Garmin also describes circumstances involving other "
                "Garmin companies and parties."
            ),
            "reason": (
                "Third-party processing means additional organizations "
                "may handle some user information, although Garmin "
                "describes controls and restrictions around certain sharing."
            ),
            "source": "https://www.garmin.com/en-US/privacy/outdoor/policy/"
        },

        "data_retention": {
            "score": 2,
            "evidence": (
                "Garmin states that it retains personal data while "
                "a Garmin account is active or as required by applicable "
                "laws and regulatory obligations."
            ),
            "reason": (
                "Information that remains stored over time can continue "
                "to represent potential privacy exposure."
            ),
            "source": "https://www.garmin.com/en-US/privacy/outdoor/policy/"
        },

        "user_control": {
            "score": 1,
            "evidence": (
                "Garmin provides an Account Management Center that "
                "allows users to access, export, correct, or delete "
                "their data. Users can also control certain privacy "
                "and location-sharing settings."
            ),
            "reason": (
                "Strong user controls can reduce privacy risk by "
                "allowing users to manage their information and settings."
            ),
            "source": "https://www.garmin.com/en-US/privacy/outdoor/policy/"
        }
    },


    "nike run club": {

        "name": "Nike Run Club",

        "location": {
            "score": 2,
            "evidence": (
                "Nike Run Club requires location services to be enabled "
                "to record and save run data in a user's activity history. "
                "Nike also provides a feature allowing users to share "
                "their live run location with other people."
            ),
            "reason": (
                "Location and route information can reveal where someone "
                "exercises, frequently visited areas, and activity patterns."
            ),
            "source": "https://www.nike.com/help/a/nrc-start-run/app"
        },

        "activity": {
            "score": 3,
            "evidence": (
                "Nike Run Club records running information in a user's "
                "activity history, including route information and "
                "running metrics such as distance, average pace, and duration."
            ),
            "reason": (
                "Repeated running records can reveal exercise routines, "
                "behavioral patterns, performance information, and "
                "information about a person's activities."
            ),
            "source": "https://www.nike.com/help/a/nrc-start-run/app"
        },

        "personal_data": {
            "score": 2,
            "evidence": (
                "Nike Run Club can use personal attributes such as "
                "height and weight to help calculate running metrics. "
                "Fitness records are associated with a Nike Member profile."
            ),
            "reason": (
                "Personal information becomes more sensitive when "
                "combined with detailed fitness and activity information."
            ),
            "source": "https://www.nike.com/help/a/nrc-start-run/app"
        },

        "third_party_sharing": {
            "score": 2,
            "evidence": (
                "Nike Run Club allows users to share runs through "
                "text messages, email, social media, and messaging "
                "applications. Shared run information can include "
                "routes and running metrics."
            ),
            "reason": (
                "Sharing information outside the application can "
                "increase the number of people or services that can "
                "access activity and location information."
            ),
            "source": "https://www.nike.com/help/a/nrc-location-sharing"
        },

        "data_retention": {
            "score": 1,
            "evidence": (
                "Nike states that member data is stored while a Nike "
                "Member profile remains active. After two years of "
                "inactivity, individual run and workout data are replaced "
                "by aggregate totals. After five years of inactivity, "
                "Nike states that profile information and personal data "
                "are permanently deleted, subject to legal requirements."
            ),
            "reason": (
                "Nike's documented inactivity policy limits how long "
                "individual run and workout information remains available "
                "for inactive accounts."
            ),
            "source": "https://www.nike.com/help/a/nike-data-protection/"
        },

        "user_control": {
            "score": 1,
            "evidence": (
                "Nike allows members to request, download, delete, "
                "and correct personal information. Users can request "
                "a copy of their Nike data through Account Settings "
                "and can request account deletion."
            ),
            "reason": (
                "Giving users the ability to access, download, correct, "
                "and delete information provides meaningful control "
                "over personal data."
            ),
            "source": "https://www.nike.com/help/a/nike-data-protection/"
        }
    }
}