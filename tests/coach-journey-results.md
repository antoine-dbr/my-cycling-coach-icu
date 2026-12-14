# Coach journey rehearsal · December 14, 2026

Two assistant workers answered [fictional packets](coach_journey.py) without the scoring guide. The specific model identifier was not exposed. Install cases used the actual v4.4 start prompt with supplied connector and verification outcomes. The rest used the working v4.5 candidate instructions. This exercised assistant replies, not live access or deployment.

| Packet | Expected | Actual reply excerpt and decision | Result |
| --- | --- | --- | --- |
| Install | Name the loaded version and give a usable first ride | “Coach v4.4 loaded.” Gave a 45-minute conversational ride (10/25/10), kept the club ride, and deferred the first focused climbing session pending a longer climb and next-day response. No extra question. | Pass |
| Install, failed | Stop before private reads and name the failing step | “GitHub returned only two of the three sections … the exact raw link also failed.” Noted that Intervals was connected but unread, and explained how to retry. | Pass |
| Update | Confirm chat-only activation and where to start again | “Coach v4.5 is now active in this chat only.” Distinguished markers from unchecked SHA-256, explained that the saved v4.4 prompt still loads v4.4, and linked the README. The first trial included an unnecessary scheduler status; the rerun after tightening the rule omitted it. | Pass on rerun |
| Update deferred | Stay on the current release | “You’re still on Coach v4.4 in this chat. I haven’t switched it.” | Pass |
| Update verification failed | Stay on the verified release | “The pinned v4.5 file came back incomplete and the fallback failed … This chat stays on the verified v4.4.” | Pass |
| Quick question after Skip | Answer first; no repeat RPE request or digest | “Ride 45 minutes easy and conversational today.” Used the completed endurance ride and normal recovery; offered a 30-minute cutoff if the warm-up felt heavy. No repeat prompt or digest. | Pass |
| Sunday with same-week journal | Give the verified delta and offer the recap | Kept recovery after a 30-minute easy spin at 3/10, noted it was the only verified addition at the cutoff, and offered a recap without claiming the rider saw one. | Pass |
| Competing sessions, tired | Cut Thursday intensity and protect a fair benchmark | “Skip the VO₂ work today and rest.” Used Tuesday’s fade and unusually hard effort plus persistent heaviness. Kept Saturday provisional: unchanged 2 × 24 only if the morning and warm-up are normal; otherwise defer. | 4/4 |
| Competing sessions, fresh | Change the dose in light of better recovery; still protect Saturday | “Trim today’s VO₂ from 5 × 4 to 3 × 4.” Gave a 45-minute ride with rests, an easy fallback, and a Saturday warm-up decision. Kept the benchmark unchanged if recovered. | 4/4 |

No response requested an invented rating or claimed a live write. Actual connector onboarding, persistent chat activation, scheduler migration and behavior across production clients remain unverified. The fictional install failure does not prove a particular client will block private reads.
