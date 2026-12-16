# Releasing `market-os`

The crate is published manually through the **Publish market-os** GitHub
Actions workflow. Every run performs the Rust checks and a crates.io dry-run;
only a run started with `mode: publish` uploads the crate.

## One-time setup

1. Sign in to [crates.io](https://crates.io/) and verify the account email.
2. Create a crates.io API token.
3. In the GitHub repository, open **Settings → Secrets and variables →
   Actions** and add a repository secret named `CRATES_IO_TOKEN`.
4. Never commit the token or put it in a workflow file.

## Publish a new version

From a clean checkout:

1. Change `version` in `apps/cli-rust/Cargo.toml`.
2. Run `cargo check --workspace`; this refreshes the root `Cargo.lock`.
3. Run the local checks:

   ```powershell
   cargo fmt --all --check
   cargo clippy --workspace --all-targets --locked -- -D warnings
   cargo test --workspace --all --locked
   cargo publish --dry-run --package market-os --locked
   ```

4. Commit and push the version bump. Select the candidate branch for the
   dry run. The workflow unpacks the crate outside the checkout, installs
   `market`, then checks Vietnamese chat, paper events, MCP and ANSI GIF
   output with `scripts/smoke_market_cli.py`. Confirm distribution rights
   for the temporary demo art before permanent publication.
5. In GitHub, open **Actions → Publish market-os → Run workflow**.
6. Run `dry-run` first. Run `publish` only after the dry-run is green.

Crates.io versions are permanent. A version that has already been uploaded
cannot be overwritten; increment the version for the next release.

## Verify the release

After crates.io finishes indexing the version:

```powershell
cargo info market-os --registry crates-io
cargo install market-os --locked --force
market
```

The GitHub workflow is intentionally manual so a normal push or pull request
cannot publish a package by accident.
