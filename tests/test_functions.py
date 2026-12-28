# -*- coding: utf-8 -*-
import wave
import numpy as np
import pytest

from zenix import generate_noise, play_noise, save_noise
from zenix import NoiseType, FadeType
from zenix.functions import NOISE_GENERATORS


@pytest.mark.parametrize("noise_type", list(NoiseType))
def test_generate_noise_seed1(noise_type):
    duration = 1.0
    sample_rate = 8000

    audio1 = generate_noise(
        noise_type=noise_type,
        duration=duration,
        sample_rate=sample_rate,
        volume=1.0,
        fade_in=0.1,
        fade_out=0.1,
        seed=4
    )

    audio2 = generate_noise(
        noise_type=noise_type,
        duration=duration,
        sample_rate=sample_rate,
        volume=1.0,
        fade_in=0.1,
        fade_out=0.1,
        seed=15
    )

    assert isinstance(audio1, np.ndarray)
    assert isinstance(audio2, np.ndarray)
    assert audio1.dtype == np.int16
    assert audio2.dtype == np.int16
    assert len(audio1) == int(duration * sample_rate)
    assert len(audio2) == int(duration * sample_rate)
    assert not all(audio1 == audio2)


@pytest.mark.parametrize("noise_type", list(NoiseType))
def test_generate_noise_seed2(noise_type):
    duration = 1.0
    sample_rate = 8000

    audio1 = generate_noise(
        noise_type=noise_type,
        duration=duration,
        sample_rate=sample_rate,
        volume=1.0,
        fade_in=0.1,
        fade_out=0.1,
        seed=40
    )

    audio2 = generate_noise(
        noise_type=noise_type,
        duration=duration,
        sample_rate=sample_rate,
        volume=1.0,
        fade_in=0.1,
        fade_out=0.1,
        seed=40
    )

    assert isinstance(audio1, np.ndarray)
    assert isinstance(audio2, np.ndarray)
    assert audio1.dtype == np.int16
    assert audio2.dtype == np.int16
    assert len(audio1) == int(duration * sample_rate)
    assert len(audio2) == int(duration * sample_rate)
    assert all(audio1 == audio2)



@pytest.mark.parametrize("noise_type", list(NoiseType))
def test_generate_noise_seed3(noise_type):
    audio1 = generate_noise(noise_type=noise_type, duration=5, seed=42)
    audio2 = generate_noise(noise_type=noise_type, duration=5, seed=42)
    assert np.array_equal(audio1, audio2)


@pytest.mark.parametrize("noise_type", list(NoiseType))
def test_generate_noise_seed4(noise_type):
    audio1 = generate_noise(noise_type=noise_type, duration=5, seed=42)
    audio2 = generate_noise(noise_type=noise_type, duration=5, seed=123)
    assert not np.array_equal(audio1, audio2)


@pytest.mark.parametrize("seed", [7, None])
def test_generate_noise_seed5(seed):
    original_state = np.random.get_state()
    generate_noise(duration=5, seed=seed)
    np.testing.assert_equal(np.random.get_state(), original_state)


@pytest.mark.parametrize("noise_type", list(NoiseType))
def test_generate_noise_all_types(noise_type):
    duration = 1.0
    sample_rate = 8000

    audio = generate_noise(
        noise_type=noise_type,
        duration=duration,
        sample_rate=sample_rate,
        volume=1.0,
        fade_in=0.1,
        fade_out=0.1,
    )

    assert isinstance(audio, np.ndarray)
    assert audio.dtype == np.int16
    assert len(audio) == int(duration * sample_rate)


@pytest.mark.parametrize("noise_type", list(NoiseType))
def test_generate_noise_volume_scaling(noise_type):
    audio_low = generate_noise(noise_type=noise_type, volume=0.1)
    audio_high = generate_noise(noise_type=noise_type, volume=1.0)

    assert np.max(np.abs(audio_high)) >= np.max(np.abs(audio_low))


def test_generate_noise_invalid_type():
    with pytest.raises(ValueError):
        generate_noise(noise_type="invalid")  # type: ignore


def test_play_noise_calls_backend(monkeypatch):
    calls = {"count": 0}

    def fake_play(_):
        calls["count"] += 1

    monkeypatch.setattr("zenix.functions.play", fake_play)

    audio = generate_noise(duration=5)
    play_noise(audio, loop=False)

    assert calls["count"] == 1


def test_play_noise_loop_break(monkeypatch):
    calls = {"count": 0}

    def fake_play(_):
        calls["count"] += 1
        raise KeyboardInterrupt

    monkeypatch.setattr("zenix.functions.play", fake_play)

    audio = generate_noise(duration=5)
    play_noise(audio, loop=True)

    assert calls["count"] >= 1


def test_save_noise_creates_file(tmp_path):
    filepath = tmp_path / "test.wav"

    audio = generate_noise(duration=5)
    save_noise(str(filepath), audio)

    assert filepath.exists()
    assert filepath.stat().st_size > 0


def test_generate_and_save_pipeline(tmp_path):
    filepath = tmp_path / "pipeline.wav"

    duration = 5
    sample_rate = 8000

    audio = generate_noise(duration=duration, sample_rate=sample_rate)
    save_noise(str(filepath), audio, sample_rate=sample_rate)

    assert filepath.exists()

    with wave.open(str(filepath), "rb") as wf:
        assert wf.getnchannels() == 1
        assert wf.getsampwidth() == 2
        assert wf.getframerate() == sample_rate
        assert wf.getnframes() == int(duration * sample_rate)


@pytest.mark.parametrize("noise_type", list(NoiseType))
def test_save_noise_all_types(tmp_path, noise_type):
    filepath = tmp_path / f"{noise_type.value}.wav"

    audio = generate_noise(noise_type=noise_type, duration=5)
    save_noise(str(filepath), audio)

    assert filepath.exists()


def test_save_preserves_audio_amplitude(tmp_path):
    filepath = tmp_path / "amp.wav"

    audio = generate_noise(volume=1.0, duration=5)
    save_noise(str(filepath), audio)

    with wave.open(str(filepath), "rb") as wf:
        frames = wf.readframes(wf.getnframes())

    loaded = np.frombuffer(frames, dtype=np.int16)

    assert np.max(np.abs(loaded)) > 0


def test_save_noise_overwrite(tmp_path):
    filepath = tmp_path / "overwrite.wav"

    audio1 = generate_noise(duration=5)
    audio2 = generate_noise(duration=6)

    save_noise(str(filepath), audio1)
    size1 = filepath.stat().st_size

    save_noise(str(filepath), audio2)
    size2 = filepath.stat().st_size

    assert size1 != size2


def test_save_does_not_modify_audio(tmp_path):
    filepath = tmp_path / "immutability.wav"

    audio = generate_noise(duration=5)
    original = audio.copy()

    save_noise(str(filepath), audio)

    assert np.array_equal(audio, original)


@pytest.mark.parametrize("fade_type", list(FadeType))
def test_generate_noise_fade_types(fade_type):
    duration = 5
    sample_rate = 100
    audio = generate_noise(
        duration=duration,
        sample_rate=sample_rate,
        fade_type=fade_type,
    )

    assert isinstance(audio, np.ndarray)
    assert audio.dtype == np.int16
    assert len(audio) == int(duration * sample_rate)


def test_generate_noise_fade_types_differ():
    linear = generate_noise(
        duration=5.0,
        sample_rate=100,
        fade_in=0.5,
        fade_type=FadeType.LINEAR,
        seed=42,
    )

    exponential = generate_noise(
        duration=5.0,
        sample_rate=100,
        fade_in=0.5,
        fade_type=FadeType.EXPONENTIAL,
        seed=42,
    )

    cosine = generate_noise(
        duration=5.0,
        sample_rate=100,
        fade_in=0.5,
        fade_type=FadeType.COSINE,
        seed=42,
    )

    quadratic = generate_noise(
        duration=5.0,
        sample_rate=100,
        fade_in=0.5,
        fade_type=FadeType.QUADRATIC,
        seed=42,
    )

    sqrt = generate_noise(
        duration=5.0,
        sample_rate=100,
        fade_in=0.5,
        fade_type=FadeType.SQUARE_ROOT,
        seed=42,
    )

    assert not np.array_equal(linear, exponential)
    assert not np.array_equal(linear, cosine)
    assert not np.array_equal(exponential, cosine)
    assert not np.array_equal(linear, quadratic)
    assert not np.array_equal(exponential, quadratic)
    assert not np.array_equal(cosine, quadratic)
    assert not np.array_equal(linear, sqrt)
    assert not np.array_equal(exponential, sqrt)
    assert not np.array_equal(cosine, sqrt)
    assert not np.array_equal(quadratic, sqrt)


@pytest.mark.parametrize("fade_out, last_sample", [(0, -24575), (0.125, -24575), (0.5, 0)])
def test_generate_noise_fade_out_sample_count(monkeypatch, fade_out, last_sample):
    def fixed_noise(samples, rng):
        return np.array([1.0, -2.0, 4.0, -3.0], dtype=np.float32)

    monkeypatch.setitem(NOISE_GENERATORS, NoiseType.WHITE, fixed_noise)

    audio = generate_noise(
        duration=1,
        sample_rate=4,
        volume=1,
        fade_in=0,
        fade_out=fade_out,
    )

    np.testing.assert_array_equal(audio, [8191, -16383, 32767, last_sample])


def test_generate_noise_exponential_fade_out():
    audio = generate_noise(
        duration=5.0,
        sample_rate=100,
        fade_out=0.5,
        fade_type=FadeType.EXPONENTIAL,
        seed=42,
    )

    assert abs(audio[-1]) < abs(audio[-50])


def test_generate_noise_cosine_fade_in():
    audio = generate_noise(
        duration=1.0,
        sample_rate=10,
        volume=0.3,
        fade_in=0.5,
        fade_out=0.1,
        fade_type=FadeType.COSINE,
        seed=7,
    )

    assert np.array_equal(audio, [0, -382, 91, 1948, -4419, 11, -4, -9830, 5700, 0])


def test_generate_noise_cosine_fade_out():
    audio = generate_noise(
        duration=1.0,
        sample_rate=10,
        volume=0.3,
        fade_in=0.1,
        fade_out=0.5,
        fade_type=FadeType.COSINE,
        seed=7,
    )

    assert np.array_equal(audio, [0, -2610, 183, 2282, -4419, 11, -4, -4915, 834, 0])


def test_generate_noise_cosine_overlapping_fades():
    audio = generate_noise(
        duration=0.7,
        sample_rate=10,
        volume=0.3,
        fade_in=0.5,
        fade_out=0.5,
        fade_type=FadeType.COSINE,
        seed=7,
    )

    assert np.array_equal(audio, [0, -396, 95, 1726, -2293, 1, 0])


def test_generate_grey_noise():
    sample_rate = 8000
    audio = generate_noise(
        noise_type=NoiseType.GREY,
        duration=5.0,
        sample_rate=sample_rate,
        fade_in=0.0,
        fade_out=0.0,
        seed=42,
    )

    assert isinstance(audio, np.ndarray)
    assert audio.dtype == np.int16
    assert len(audio) == 40000

    signal = audio.astype(np.float64)
    assert abs(signal.mean()) < 0.01 * signal.std()

    freqs = np.fft.rfftfreq(len(signal), d=1.0 / sample_rate)
    power = np.abs(np.fft.rfft(signal)) ** 2
    total_power = power.sum()
    assert total_power > 0
    assert power[freqs < 20.0].sum() / total_power < 0.01

    low_mid_power = power[(freqs >= 100.0) & (freqs < 1000.0)].mean()
    high_power = power[(freqs >= 2000.0) & (freqs <= 4000.0)].mean()
    assert low_mid_power > high_power


@pytest.mark.parametrize("sample_rate", [96000, 192000])
def test_generate_grey_noise_high_sample_rate(sample_rate):
    duration = 1.0
    audio = generate_noise(
        noise_type=NoiseType.GREY,
        duration=duration,
        sample_rate=sample_rate,
        fade_in=0.0,
        fade_out=0.0,
        seed=42,
    )

    assert isinstance(audio, np.ndarray)
    assert audio.dtype == np.int16
    assert len(audio) == int(duration * sample_rate)

    signal = audio.astype(np.float64)
    freqs = np.fft.rfftfreq(len(signal), d=1.0 / sample_rate)
    power = np.abs(np.fft.rfft(signal)) ** 2

    audible_mean = power[(freqs >= 1000.0) & (freqs <= 20000.0)].mean()
    ultrasonic_mean = power[freqs > 20000.0].mean()

    assert audible_mean > 0
    assert np.isfinite(ultrasonic_mean)
    assert ultrasonic_mean < audible_mean * 10.0


def test_generate_grey_noise_reproducibility():
    audio1 = generate_noise(
        noise_type=NoiseType.GREY,
        duration=5.0,
        sample_rate=8000,
        seed=42
    )

    audio2 = generate_noise(
        noise_type=NoiseType.GREY,
        duration=5.0,
        sample_rate=8000,
        seed=42
    )

    assert np.array_equal(audio1, audio2)
