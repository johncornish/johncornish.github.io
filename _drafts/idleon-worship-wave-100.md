---
layout: post
title: "From Wave 86 to 100: Rethinking IdleOn Tower Defense"
date: 2026-12-16 09:21:00 -0700
categories: ["Robot Conversations"]
description: "A conversation about tower synergy, concentrated damage, and breaking through a Worship bottleneck."
---

*Selected excerpts from a conversation on December 16, 2026. Screenshot descriptions replace the original images. The robot's game-mechanics claims are preserved as advice from the conversation, not independently verified instructions; its reference screenshot was from the wrong map.*

{% capture message %}
*[Screenshots: waves 84 and 86, with all ten lives remaining.]*

Do you understand where I'm stuck and what I'm playing?
{% endcapture %}
{% include conversation-message.html speaker="Creator" text=message %}

{% capture message %}
Yes! You're playing **Legends of Idleon**, specifically the **Worship tower defense** minigame.

You're at waves 84–86, and you've got a fairly developed tower setup. I can see:

- **Worship level:** 76
- **Lives:** 10/10
- **Unspent points:** 2,475 at wave 86
- **Wave 86:** 45 enemies with 1.38 million health indicated.
- Enemies are accumulating across all three platforms despite your towers continuously attacking.

It looks like you're hitting a damage-throughput bottleneck rather than a survivability problem.
{% endcapture %}
{% include conversation-message.html speaker="Assistant" text=message %}

{% capture message %}
Virtually every single tower has gone through enough level upgrades to get through its second major upgrade. So the first is four levels, and then I get a choice between two options, and then five more levels, and a choice between two options. And for all of them, um, Voidinator, Boulder Roller, Kraken, Cos- Player, Poesonic Elder, and my several Storm Callers and um Party Starters, I think that's the mix up I have. So they all have um each of both of their upgrades and they're like level 11 or 12. And um the Storm Callers are doing like two thousand damage. Um so I'm wondering what's the strategy I need? Do I need two Voidinator Towers and zero Boulder Rollers in favor of more Storm Callers and more Party Starters, or um what would, what does your knowledge say from your research
{% endcapture %}
{% include conversation-message.html speaker="Creator" text=message %}

{% capture message %}
I think your biggest opportunity is to stop treating every tower as equally deserving of upgrades. The strongest late-game strategy is actually to create a concentrated kill zone, rather than spread damage across the map.

I found a Worship strategy guide updated December 10 that recommends the following:

- **Poisonic Elder:** Make this your primary damage dealer. Choose A twice to extend poison cloud duration, then B repeatedly to increase damage frequency.
- **Stormcaller:** Surprisingly, its primary value is critical-hit support. Five B upgrades across your Stormcallers provide up to 100% critical-hit chance to towers within their overlapping range.
- **Party Starter:** Prioritize A, which grants nearby towers 25% additional attack speed per upgrade. Keep stacking until your Kraken's attack interval approaches 0.30 seconds.
- **Voidinator:** Place one near the enemy spawn. Choose B repeatedly, since each grants 20% map-wide bonus damage. Add a second if enemies are retaining their special abilities.
- **Kraken Cosplayer:** Choose B once for knockback, then A repeatedly for additional underlings.
- **Frozone Malone:** Choose A repeatedly to strengthen slowing effects.
- **Boulder Roller:** Eventually phase these out in favor of sufficiently developed Poisonic Elders.

The interesting thing is that Party Starters improve both your offensive output and your ability to contain enemies. They're potentially much more valuable than another direct damage tower.

With your remaining 2,475 points, I'd first check whether your damage towers have 100% critical-hit chance, then invest heavily in Party Starters and Poisonic Elder upgrades.

I would also stop advancing waves until you've cleared the backlog.

Your 10 out of 10 lives suggest you're already doing reasonably well at containment. I suspect you're underutilizing the synergy between towers rather than simply lacking towers, although your underlying Construction levels could still be limiting your damage.
{% endcapture %}
{% include conversation-message.html speaker="Assistant" text=message %}

{% capture message %}
Okay, that's starting to make sense. No more Boulder Rollers because of their negligible damage to extremely powerful enemies. Check. I'll I'll implement that. Also, maybe fewer towers, but I wonder which zone should I make into the kill zone? I don't know if you saw, there's basically three different distinct platforms. One of them has a step down. So those little Kraken eyeball things can't climb up the steps to get to that smaller platform by the spawn. So I'm wondering, what should live in the spawn area? Where should be the main kill zone? And how should I construct that to keep them stuck there for maximum damage? And and what's going to be the max doing the maximum damage? Is that the Storm Caller crit upgrade stacking on top of all the Poisonic Elders plus all of the damage upgrades from the Party Starters? And I got to the place where the next tower that I purchased would have cost twenty thousand points, as opposed to the previous one costing like eight thousand points. So I saw this ridiculous exponential climb of new tower cost, but it appears that the upgrade path of any given tower is the exactly is exactly the same no matter how many towers are on the map. So, perhaps I could have two, you know, one or two less towers, and um, or several less towers, but much higher upgraded towers. Do you have information on that from the internet
{% endcapture %}
{% include conversation-message.html speaker="Creator" text=message %}

{% capture message %}
The beautiful thing about this arrangement is that you're improving several dimensions of damage simultaneously: critical hits, attack frequency, poison duration, poison tick frequency, damage bonuses and enemy exposure time.

And I agree with your economic observation. Going from 8,000 to 20,000 points represents a 150% increase in placement cost. I couldn't independently verify the exact cost formula, but at those prices, I'd prioritize unlocking additional major upgrades on existing towers instead of purchasing another tower at level one.

I'd particularly experiment with fewer, more powerful Poisonic Elders and heavily upgraded support towers. You don't need every tower at level 12. You need each tower sufficiently upgraded to fulfill its particular purpose.

One additional thing worth investigating is **Slow Roast Wiz**, an Equinox upgrade that increases tower damage as time passes during a wave. Combined with near-permanent enemy containment, that can fundamentally change how far you're able to progress.
{% endcapture %}
{% include conversation-message.html speaker="Assistant" text=message %}

{% capture message %}
Please show me the screenshot.
{% endcapture %}
{% include conversation-message.html speaker="Creator" text=message %}

{% capture message %}
Here's the actual **wave 120 Goblin Gorfest setup**, from the December 10 guide.

[Full strategy guide](https://gameslikefinder.com/article/idleon-tower-defence-setup-guide/)
{% endcapture %}
{% include conversation-message.html speaker="Assistant" text=message %}

{% capture message %}
Okay, well that's the wrong map. But nonetheless, it is very informative in terms of the length of lane in which they want to be doing.
{% endcapture %}
{% include conversation-message.html speaker="Creator" text=message %}

{% capture message %}
damage to the enemies and where they place the party starters off to the side where they're not really helping much. So
{% endcapture %}
{% include conversation-message.html speaker="Creator" text=message %}

{% capture message %}
Interesting, can you guide me towards where I can get upgrades on damage? Sounds like that was something cooking related on world four
{% endcapture %}
{% include conversation-message.html speaker="Creator" text=message %}

{% capture message %}
There are actually three major account-wide upgrades that could help you break through wave 86. The cooking upgrade is one of them, but the Equinox upgrade is potentially much more powerful.

- **World 3 – Equinox Valley – Slow Roast Wiz:** Every upgrade level adds 1% tower damage per second, beginning ten seconds into a wave. This is particularly powerful with your Kraken containment strategy, because the longer you hold enemies, the stronger your towers become. Starting a new wave resets the bonus.
- **World 3 – Atom Collider – Oxygen: Wizard Maximizer:** Increases maximum Construction tower levels and unlocks a global tower damage bonus of 2% for every Construction tower level above 50. Even towers you never deploy can contribute.
- **World 4 – Cooking – Cannoli:** Grants 1% additional tower defense points per meal level. At level 50, you're earning 50% more points to purchase and upgrade towers. It doesn't directly increase damage.

I'd visit Equinox Valley first. If you've never invested in Slow Roast Wiz, that could explain why you're struggling despite having successfully contained enemies without losing lives.
{% endcapture %}
{% include conversation-message.html speaker="Assistant" text=message %}

{% capture message %}
*[Screenshots: waves 96, 100 and 110, all showing ten lives remaining.]*

Yo, I got to level 100 and then just blitzed all the waves to end the game so I can start over with my save at level 100 with more powerful towers in the future and get a lot further because my strategy is so much better
{% endcapture %}
{% include conversation-message.html speaker="Creator" text=message %}

{% capture message %}
Let's go! 🤸🏻 Wave 86 to **wave 100 with all 10 lives intact**, purely through better strategy.

What I particularly like about your redesigned layout:

- **Top platform:** Voidinator, Frozone Malone and poison damage.
- **Middle platform:** A concentrated kill zone with overlapping poison clouds and two Kraken Cosplayers.
- **Bottom platform:** Three Stormcallers and two Party Starters providing support without consuming valuable space in your main kill zone.
- **Zero Boulder Rollers.**

You've effectively separated your towers into three functional categories: enemy conditioning, containment and damage, and amplification.

And even when you deliberately rushed to wave 110, your defenses were still holding 226 enemies with 64.6 million indicated health without losing a life!

That suggests your containment strategy is substantially stronger than your current damage capacity.

**Your next progression bottleneck is probably Construction rather than tower placement.** Between Slow Roast Wiz, higher base tower levels and additional starting points from your new record, your next serious attempt could go considerably further.

Much better to improve your account-wide multipliers now than spend another hour grinding against an exponential health curve.
{% endcapture %}
{% include conversation-message.html speaker="Assistant" text=message %}
