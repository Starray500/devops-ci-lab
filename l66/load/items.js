// A short load test for staging: fails the job if it misses its targets.
import http from 'k6/http';
import { check } from 'k6';

export const options = {
  vus: Number(__ENV.VUS || 20),
  duration: __ENV.DURATION || '30s',
  thresholds: {
    http_req_failed: ['rate<0.01'],    // under 1% errors
    http_req_duration: ['p(95)<200'],  // 95% under 200 ms
  },
};

export default function () {
  const res = http.get(`${__ENV.BASE_URL}/items/SMOKE-1`);
  check(res, { 'status is 200': (r) => r.status === 200 });
}
