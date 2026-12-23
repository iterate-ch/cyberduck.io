Title: Google Drive users: register your own OAuth client ID before April 2027
Date: 2026-12-11 12:00
Modified: 2026-12-23 12:00
Category: Cyberduck
Categories: Cyberduck, Mountain Duck
Author: David Kocher
Slug: google-drive-api-usage-limits-2027
Summary: Google is introducing new usage tiers for Google Workspace APIs including Google Drive. From April 1, 2027, connections using the OAuth client ID built into Cyberduck and Mountain Duck will be severely rate limited. Register your own client ID to keep access.

![Google Workspace](/2026/12/Google-Workspace-Header.png)

Google has informed us about new usage limits for the Google Workspace APIs, starting with Gmail, Drive and Calendar. The changes apply to the OAuth client ID that Cyberduck and Mountain Duck register with Google and use by default when you connect to *Google Drive*.

<div class="alert alert-warning" role="alert"><strong>Action recommended:</strong> Connections to Google Drive using the default client ID will be severely rate limited from April 1, 2027. To avoid interruptions, <a href="https://docs.cyberduck.io/tutorials/custom_oauth_client_id/">register your own OAuth client ID</a> with Google.</div>

## What Is Changing

Google is introducing two usage tiers for the Workspace APIs:

-   *Standard* tier. No cost, with published usage quotas (rate limits).
-   *Scaled* tier. For projects that need a higher usage quota, charged for usage above a daily free allowance starting April 1, 2027.

Technical enforcement begins on **February 1, 2027**. Projects with higher usage limits today, which is the case for the application registered for Cyberduck and Mountain Duck, are changed to the Standard tier rate limits on **April 1, 2027** unless they opt into the paid Scaled tier. Any new quota increase request already requires the Scaled tier.

All Cyberduck and Mountain Duck users share this single OAuth application, and API requests from all users count towards its one quota. The Standard tier limits for the Google Drive API are enforced per project, and therefore shared by all our users:

-   1,000,000 quota units per minute per project.
-   325,000 quota units per minute per user per project.
-   1 TB of downloads per day per project.

The combined usage of our users exceeds these limits by a wide margin. Once all users together have downloaded 1 TB on a given day, transfers will be throttled for everyone until the quota resets. Opting into the Scaled tier is not an option for us either: at current usage, Google's cost estimator shows charges of about **$82,000 for 30 days**, or close to one million dollars per year.

We are not alone. Other open source projects relying on a shared client ID face the same issue, as [announced by rclone](https://forum.rclone.org/t/google-drive-and-google-photos-users-action-required/54005) for its Google Drive and Google Photos users.

<div class="alert alert-info" role="alert"><strong>Update December 21, 2026:</strong> Google Cloud support has confirmed that there is no exemption for open source or desktop applications. The only exception applies to applications for internal use within an organization. There is also no option to cap charges on the Scaled tier: usage above the daily free allowance is billed automatically. Registering your own OAuth client ID is therefore the only way to continue using Google Drive without interruption.</div>

<div class="alert alert-info" role="alert"><strong>Update December 23, 2026:</strong> Google Cloud support has escalated our request to the Google Workspace API product and pricing teams. We have asked for an exception for open source projects, for quota to be attributed to individual users, or for more time to migrate. There is no date for a decision yet.</div>

## What You Can Do

Register your own OAuth client ID in the Google Cloud Console. Requests then count towards the Standard tier quota of your own project, which is sufficient for individual use and free of charge.

1.  Follow the [step-by-step instructions](https://docs.cyberduck.io/tutorials/custom_oauth_client_id/) to create an OAuth client ID with access to the Google Drive API in your Google Cloud project.
2.  Create a custom connection profile with your *Client ID* and *Client Secret* as described in the documentation.
3.  Change your existing Google Drive bookmarks to use the new connection profile and log in again when prompted.

This applies to both [Cyberduck](https://cyberduck.io/) and [Mountain Duck](https://mountainduck.io/). Users of *Google Cloud Storage* are not affected by the change to Google Workspace API usage limits.

## Get Help

If you run into problems, please open a ticket on [GitHub](https://github.com/iterate-ch/cyberduck/issues).
