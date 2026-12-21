"""Validate the creator's source-absolute clips.json contract using stdlib only."""
import argparse
import json
import math
from pathlib import Path


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def validate(data, source_duration=None):
    errors = []
    if source_duration is not None and (not number(source_duration) or source_duration <= 0):
        return ['source duration must be a positive finite number']
    if not isinstance(data, dict):
        return ['document must be a JSON object']
    if not isinstance(data.get('stream_id'), str) or not data['stream_id'].strip():
        errors.append('stream_id must be a nonempty string')
    clips = data.get('clips')
    if not isinstance(clips, list):
        return errors + ['clips must be an array; legacy source_segments files require explicit migration']
    ids = set()
    for i, clip in enumerate(clips):
        label = f'clips[{i}]'
        if not isinstance(clip, dict):
            errors.append(f'{label} must be an object')
            continue
        for key in ['id', 'title']:
            if not isinstance(clip.get(key), str) or not clip[key].strip():
                errors.append(f'{label}.{key} must be a nonempty string')
        clip_id = clip.get('id')
        if isinstance(clip_id, str):
            if clip_id in ids:
                errors.append(f'{label}.id is duplicated')
            ids.add(clip_id)
        if clip.get('priority') not in ['high', 'medium', 'low']:
            errors.append(f'{label}.priority must be high, medium or low')
        if clip.get('verification') not in ['verified', 'partially_verified', 'unverified']:
            errors.append(f'{label}.verification has an unsupported value')
        for key in ['opening_dialogue', 'closing_dialogue', 'editor_notes']:
            if not isinstance(clip.get(key), str):
                errors.append(f'{label}.{key} must be a string')
        if isinstance(clip.get('editor_notes'), str) and not clip['editor_notes'].strip():
            errors.append(f'{label}.editor_notes must explain the edit and verification status')
        if clip.get('verification') == 'verified' and 'GAMEPLAY VERIFICATION REQUIRED' in str(clip.get('editor_notes', '')):
            errors.append(f'{label} cannot be verified while gameplay verification is required')
        segments = clip.get('segments')
        if not isinstance(segments, list) or not segments:
            errors.append(f'{label}.segments must be a nonempty array')
            continue
        durations = []
        valid_timing = True
        for j, segment in enumerate(segments):
            name = f'{label}.segments[{j}]'
            if not isinstance(segment, dict):
                errors.append(f'{name} must be an object')
                valid_timing = False
                continue
            start, end = segment.get('start'), segment.get('end')
            if not number(start) or not number(end) or start < 0 or end <= start:
                errors.append(f'{name} requires finite source seconds with 0 <= start < end')
                valid_timing = False
            else:
                durations.append(end - start)
                if source_duration is not None and end > source_duration:
                    errors.append(f'{name}.end exceeds source duration')
                if end - start > 30 + 1e-6:
                    errors.append(f'{name} alone exceeds 30 seconds')
            if not isinstance(segment.get('purpose'), str) or not segment['purpose'].strip():
                errors.append(f'{name}.purpose must be a nonempty string')
        total = clip.get('total_duration')
        if not number(total) or total <= 0:
            errors.append(f'{label}.total_duration must be positive finite seconds')
        if valid_timing:
            calculated = math.fsum(durations)
            if calculated > 30 + 1e-6:
                errors.append(f'{label} combined duration {calculated:.6f}s exceeds 30 seconds')
            if number(total) and not math.isclose(total, calculated, rel_tol=0, abs_tol=1e-6):
                errors.append(f'{label}.total_duration {total} does not match calculated {calculated:.6f}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', type=Path)
    parser.add_argument('--source-duration', type=float)
    args = parser.parse_args()
    try:
        data = json.loads(args.path.read_text(encoding='utf-8-sig'))
    except (OSError, ValueError) as exc:
        print(f'INVALID: {exc}')
        return 1
    errors = validate(data, args.source_duration)
    if errors:
        print('\n'.join(f'INVALID: {error}' for error in errors))
        return 1
    count = len(data['clips'])
    print(f'VALID: {count} clips; segment bounds, required fields and combined 30-second budgets checked.')
    print('Audio, gameplay, timestamp precision, narrative continuity and rendered duration are not verified by this validator.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
