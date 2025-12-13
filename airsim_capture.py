#!/usr/bin/env python3
"""Capture synchronized stereo images from AirSim and save to disk."""
import airsim, os, cv2, numpy as np, argparse, time

def to_bgr(resp):
    if resp is None or resp.width==0: return None
    arr = np.frombuffer(resp.image_data_uint8, dtype=np.uint8)
    img = arr.reshape(resp.height, resp.width, 3)
    return cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

def main(out, n, sleep):
    client = airsim.MultirotorClient()
    client.confirmConnection()
    client.enableApiControl(True)
    client.armDisarm(True)
    os.makedirs(out, exist_ok=True)
    for i in range(1, n+1):
        responses = client.simGetImages([
            airsim.ImageRequest('front_left', airsim.ImageType.Scene, False, False),
            airsim.ImageRequest('front_right', airsim.ImageType.Scene, False, False)
        ])
        L = to_bgr(responses[0])
        R = to_bgr(responses[1])
        if L is None or R is None:
            print('Empty response, retrying...'); time.sleep(0.2); continue
        cv2.imwrite(os.path.join(out, f'left_{i:03d}.png'), L)
        cv2.imwrite(os.path.join(out, f'right_{i:03d}.png'), R)
        print(f'Saved pair {i:03d}')
        time.sleep(sleep)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out', default='images')
    p.add_argument('--n', type=int, default=50)
    p.add_argument('--sleep', type=float, default=0.2)
    a=p.parse_args(); main(a.out, a.n, a.sleep)
