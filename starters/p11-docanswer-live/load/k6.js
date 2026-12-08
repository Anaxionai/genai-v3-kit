// DocAnswer's load test (task 20): k6 in the grafana/k6 container (tag in the kit's VERSIONS.md).
// The command is in STARTER.md ("Run k6"). It needs BASE_URL, DA_USER and DA_PASS from -e flags:
// never write the password in this file.
import http from "k6/http";
import { check, sleep } from "k6";

// load/questions.json: an array of 20 question strings from your test set (questions.example.json
// shows the form). open() reads it once, when k6 starts.
const QUESTIONS = JSON.parse(open("./questions.json"));
const BASE_URL = __ENV.BASE_URL;

// --vus and --duration come from the command line.
export const options = {
  // TODO(task 20): thresholds for http_req_failed (a rate) and http_req_duration (p(95) in ms).
  thresholds: {},
};

// Runs once: sign in and hand the token to every virtual user.
export function setup() {
  // TODO(task 20): POST form data username=__ENV.DA_USER, password=__ENV.DA_PASS to /token; check
  // the status is 200; return { token: <access_token> }.
  throw new Error("TODO(task 20): sign in once in setup()");
}

// Runs again and again for each virtual user.
export default function (data) {
  // TODO(task 20): pick a random question, http.post to /ask with JSON and the Bearer token,
  // check status 200, then sleep 1 to 3 seconds.
  throw new Error("TODO(task 20): ask one random question");
}
