#!/bin/bash

# ব্যাকগ্রাউন্ডে WARP ডেইমন চালু করা
warp-svc --accept-tos &
sleep 3

# ডিভাইস রেজিস্টার করা (যদি আগে করা না থাকে)
warp-cli --accept-tos registration new || true

# ফুল টানেলের বদলে Proxy Mode সেট করা (Render কন্টেইনারের জন্য জরুরি)
warp-cli --accept-tos mode proxy
warp-cli --accept-tos proxy port 40000

# WARP কানেক্ট করা
warp-cli --accept-tos connect
sleep 3

# FastAPI সার্ভার চালু করা
exec uvicorn app:app --host 0.0.0.0 --port ${PORT:-10000}
