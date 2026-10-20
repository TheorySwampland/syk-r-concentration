# Retained 122/131 retirement result

Status: actual root-authorized eight-member retirement **PASS**, operation `retire-122-131-eight-01`. The [verified receipt](undecic-retained-archive/catalog/retire-122-131-eight-01.verified.json) is 36281 bytes, SHA256 `d62be13787f76f37f001f46e6b02dbcdee73fca90af79016acc7ad73ac1e439e`. Its [root GO](undecic-retained-archive-v2-122-131-root-go.json) is pinned at `4e211c96be16a6673669f2636ea7a6dbaec7eec960b4e92c9549074c2156fc14`. The recorded stage ran from `2026-10-20T12:20:52.738600+00:00` to `2026-10-20T12:20:58.271951+00:00`.

The exact set was B factor, X, S, and S factor for each of 122 and 131. All eight named raw links were unlinked. The eight verified compressed objects, pending aliases, accepted certificates, source/build evidence, and operation receipts were preserved. The [copy summary](undecic-retained-archive-v2-122-131-copy-summary.json) records **2,949,753,904 compressed bytes**. Each original remains bound to its accepted logical path and verified archive mapping for explicit restoration.

| Recorded quantity | Bytes |
| --- | ---: |
| Nominal raw bytes unlinked | 10,465,174,768 |
| Physical free before unlink | 28,235,046,912 |
| Physical free after all raw descriptors closed | 37,730,267,136 |
| Observed physical-free increase at that point | 9,495,220,224 |
| Later free-space sample in the receipt resource record | 38,607,724,544 |

These are distinct observations within the recorded stage interval; the receipt does not timestamp each sample separately. Nominal bytes are not a measurement of reclaimed capacity. The stage lasted 5.533 seconds and sampled peak aggregate resident memory of 50,020,352 bytes, within the 300-second and 8-GiB limits.

The receipt field `other_raw_members_preserved: false` means every member of this named set was retired. It provides no permission or evidence for deleting an unnamed path.

Using the after-raw-descriptor snapshot only, the type-113 initial guard of 28,311,879,932 bytes would have 9,418,387,204 bytes of headroom. This subtraction is a planning projection, not fresh launch admission. The next authorized priority is the q9 construct/factor/check pilot; no type-113 numerical GO or type-032 copy GO is asserted here.

This report read only bounded retirement/GO/copy-summary metadata. It performed no raw/object read, hash, stat, or operation. The [JSON result](undecic-retained-archive-v2-122-131-retirement-result.json), SHA256 `cf329e8f4ab966546a5fe2a300073eebe4846148ddbb37564f0e000b577cffe6`, includes exact member and source pins plus the bounded storage-closure file list.
