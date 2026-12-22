# Snow & Moon GitHub Profile — Setup

Prepared for the public profile repository `Fusuni-ark2/Fusuni-ark2`.

## Included
- `README.md`: profile layout.
- `assets/`: Snow & Moon banner and divider.
- `scripts/generate_stats.py`: creates statistics and language SVGs using the GitHub REST API.
- `.github/workflows/update-profile.yml`: generates cards and contribution snake, then commits generated SVGs.
- `profile/`: placeholder SVGs so README images render before the first workflow run.

## Apply this package
1. Back up your current repository folder.
2. Extract this ZIP into the existing local repository folder and allow the listed files to be replaced.
3. Keep unrelated project files. This package only replaces profile-related files.
4. Confirm the workflow path is `.github/workflows/update-profile.yml`.
5. Commit and push:

   ```bash
   git add README.md assets profile scripts .github/workflows/update-profile.yml .gitignore SETUP.md
   git commit -m "chore: rebuild snow moon profile"
   git push origin main
   ```

6. On GitHub, open Actions → Update Snow Moon Profile → Run workflow.
7. Wait for all steps to pass. The workflow also runs daily.

## Repository permission
The workflow declares `contents: write`. If the auto-commit step cannot push, open Settings → Actions → General → Workflow permissions, select Read and write permissions, and save.

## Notes
- Statistics are based on public account/repository metadata and language byte counts; they do not measure programming skill.
- Language totals use up to 30 most recently updated non-fork public repositories.
- Contribution Snake reflects GitHub contribution activity and can be sparse if the account has few contributions.
- No personal access token is required; the workflow uses the built-in `GITHUB_TOKEN`.
