# v1.10.8 — German reunification fix

- Removed the AI-only exception in the daily GER successor-offer on_action. Both AI and player now need SP29_GER_delegates (Invite the Successor Delegates).
- Added the same focus requirement to the shared SP91_GER_peaceful_reunification scripted trigger and to all six sp29.40–45 recipient event triggers and acceptance effects. Previously queued events cannot annex states before the focus is complete.
- Preserved the existing focus reward, AI acceptance weights, weekly offer spacing for the non-fascist route and independent RHI policy. Existing military-route decisions still require their corresponding focuses.
- Removed states 42 and 51 from SP84_germany_united, matching the optional Rhineland policy of SP29_GER_union. This also fixes the dependent Poznań/Gdynia demands, Polish campaign and anti-Poland AI restriction. All other unification requirements remain.
- No starting borders, focus costs, advisors or other gameplay changed. No live HOI4 testing performed.
