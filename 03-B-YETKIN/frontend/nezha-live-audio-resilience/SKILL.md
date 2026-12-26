---
name: nezha-live-audio-resilience
description: >-
  Nezha Gemini Live WebSocket oturum dayanıklılığı: 15 dakikalık zaman aşımında otomatik yeniden
  bağlanma, PyAudio akışının güvenli bırakılması ve ses kuyruğu temizliği. Canlı ses oturumu
  kopuyorsa kullan.
---

# Nezha Live Audio Connection & Driver Resilience

This skill defines the connection stability, driver cleanup, and WebSocket session resilience architecture for Nezha's real-time voice loop.

## Key Technical Resilience Rules

### 1. PyAudio Safe Stream Release
When closing PyAudio input (`_listen_audio`) or output (`_play_audio`) streams, ALWAYS call `stream.stop_stream()` before `stream.close()`. Calling `close()` without stopping active streams locks Windows PortAudio driver threads.

```python
finally:
    if stream:
        try:
            if stream.is_active():
                stream.stop_stream()
            stream.close()
        except Exception as err:
            _gunluk.yaz("UYARI", f"Ses akışı kapatma hatası: {err}")
```

### 2. Audio Queue Flushing on Disconnect
When Google Gemini Live API terminates the WebSocket session (~15-minute session timeout), immediately flush stale PCM chunks from `audio_in_queue` and `out_queue` before attempting reconnection:

```python
except Exception as e:
    self.session = None
    if hasattr(self, "audio_in_queue") and self.audio_in_queue:
        while not self.audio_in_queue.empty():
            try: self.audio_in_queue.get_nowait()
            except Exception: break
    if hasattr(self, "out_queue") and self.out_queue:
        while not self.out_queue.empty():
            try: self.out_queue.get_nowait()
            except Exception: break
```

### 3. Reconnection Loop & Exponential Backoff
- Standard disconnect: Wait 3 seconds and reconnect (`client.aio.live.connect`).
- 429 Quota Exhaustion / Rate Limit: Exponential backoff `bekle = min(3 * (2 ** self._hata_sayisi), 300)` (3s, 6s, 12s, 24s, 48s, 96s, 300s).

### 4. Real-time Audio Wave Normalization (RMS to dB)
```python
_p = np.frombuffer(data, dtype=np.int16)
if _p.size:
    _x = _p.astype(np.float32) / 32768.0
    _rms = float(np.sqrt(np.mean(_x * _x)))
    if _rms > 1e-6:
        _db = 20.0 * math.log10(_rms)
        _bar = (_db + 84.0) / 64.0  # -84 dB noise floor to -20 dB max
    else:
        _bar = 0.0
```
