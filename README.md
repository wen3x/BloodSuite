# BloodSuite

A native Linux workspace for inspecting HTTP exchanges and debugging your own applications. Built in [Blood](https://github.com/anomalyco/blood) with Blood UI.

**Status** · Early development, targeting Linux x86-64. The [roadmap](ROADMAP.md) describes the planned features. See [current progress](docs/progress/CURRENT.md) for what has actually been tested.

[Build and test on Linux](docs/development/linux.md)

## Design

- Keep sessions local. No accounts or analytics.
- Preserve the original message when editing a copy.
- Share one inspector across history, browser debugging and API tools.
- Keep the interface responsive on large projects. Test with synthetic data.
- Prefer Blood for application logic. Use maintained native libraries through small, tested interfaces where needed.

## License

[MIT](LICENSE)
