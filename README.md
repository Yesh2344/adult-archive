# Adult Archive

I forked the original Hentai‑Park project because I liked its feature set and wanted a cleaner name and a few quality‑of‑life tweaks.

## Install

### Android / iOS
Download the latest APK or IPA from the Releases page and install as usual.

### Web
```sh
git clone https://github.com/yourname/adult-archive.git
cd adult-archive/clients/web
pnpm install
pnpm dev
```

### Desktop (Windows/macOS/Linux)
See the `README` in `clients/linux` for building the native binaries.

## Usage

Run the web client with `pnpm dev` and open `http://localhost:3000` in your browser. The mobile apps work out of the box after installation.

## What I changed

- Renamed the project to **Adult Archive** and updated all package identifiers.
- Added a lightweight health‑check endpoint (`extras/healthcheck.py`) that can be used by Docker or Kubernetes.
- Introduced a small CLI helper (`extras/cli_extras.py`) to list available sites and clear caches.
- Bumped the version to **2.0.0** and cleaned up the TypeScript build scripts.
- Fixed a few TypeScript warnings and updated dependencies to the latest stable releases.
- Improved the README to reflect the new name and provide clearer setup steps.

## Acknowledgements

Big thanks to the maintainers of [twobirdsfly/Hentai-Park](https://github.com/twobirdsfly/Hentai-Park) – this project started as a fork of their work and I built on top of it.