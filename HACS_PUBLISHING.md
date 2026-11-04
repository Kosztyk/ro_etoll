# RO eToll — Publication in HACS

1. Verify HACS, Hassfest and Packaging checks on the preparation PR.
2. Merge into main after checks pass, then validate the main push.
3. The release workflow publishes v1.0.3 only after the main push validation
   succeeds. If it cannot publish, create a full GitHub Release manually
   targeting that validated commit.
4. Confirm the release was published after successful validation.
5. Test in HACS > Custom repositories, type Integration, using
   https://github.com/Kosztyk/ro_etoll
6. The HACS catalog submission already exists at
   https://github.com/hacs/default/pull/12451. Do **not** create a duplicate.
7. After the v1.0.3 release and HACS/Hassfest checks pass, update the existing
   PR release and CI links and respond to the requested changes to ask for
   reconsideration, as instructed by the reviewer.

Do not request unrelated maintainer reviews or create duplicate HACS submissions.
Publication requirements: https://www.hacs.xyz/docs/publish/start/
