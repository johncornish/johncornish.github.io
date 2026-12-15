---
layout: post
title: "Example Robot Conversation — Replace Before Publishing"
date: 2026-12-15 12:00:00 -0700
categories: ["Robot Conversations"]
description: "A template for conversations between Creator and Assistant."
---

{% comment %}
Copy this draft to _posts/YYYY-MM-DD-your-conversation.md when ready.
Update the title, date, and description. Keep the Robot Conversations category.
Use one capture/include pair per message, in the order spoken.
Use speaker="Creator" for your messages and speaker="Assistant" for the robot.
The include supplies the icon, speaker label, alignment, and bubble styling.
Keep original speaker wording intact; don't add an artificial conclusion.
Markdown within a message (including multiple paragraphs, links, and emphasis)
is rendered by the include. Delete this comment before publication.
{% endcomment %}

{% capture message %}
This is an example of a Creator message. Replace it with your own words.

A second paragraph can stay in the same message.
{% endcapture %}
{% include conversation-message.html speaker="Creator" text=message %}

{% capture message %}
This is an example of an Assistant response. Replace it with the actual reply.
{% endcapture %}
{% include conversation-message.html speaker="Assistant" text=message %}
