# Meet Deep email and video tracking

Run these commands from the Jade Waves website workspace.

```sh
python3 scripts/seo/meet_deep_tracking.py link "Recipient or company name"
python3 scripts/seo/meet_deep_tracking.py report
```

Create one link per recipient. In that recipient's email, attach the new URL to both the thumbnail and the fallback text link. The published JPEG stays the same for everyone. Run the report again whenever you need updated counts. The report command prints the path to the private HTML report.

The local link labels and report are stored in `~/Library/Application Support/Jade Waves/Meet Deep/`. The report uses the existing read-only Google Analytics configuration. Do not publish the report or the recipient database.

A link visit is counted after the tagged page is visible for 1.2 seconds. An email security scanner can still generate a visit. Forwarded URLs retain their original recipient label. The public untagged link contributes playback milestones to the aggregate report without a recipient label.

A start is recorded when playback begins, halfway at 50% actual media played, and completion after playback reaches the end with at least 95% played. Scrubbing forward alone does not satisfy the watch threshold. Each event is sent once per page load. The report shows event counts and Analytics users separately. Processing delays and privacy settings can affect the counts.
