

import http from 'k6/http';
import { check, sleep } from 'k6';


export const options = {

  stages: [
    { duration: '10s', target: 5 },   
    { duration: '20s', target: 10 },  
    { duration: '10s', target: 0 },   
  ],
  

  thresholds: {
    http_req_duration: ['p(95)<500'], 
    http_req_failed: ['rate<0.01'],
  },
  

  discardResponseBodies: true, 
};


const BASE_URL = 'https://jsonplaceholder.typicode.com';

export default function () {

  const postsResponse = http.get(`${BASE_URL}/posts`);
  
  check(postsResponse, {
    'GET /posts status is 200': (r) => r.status === 200,
    'GET /posts response time < 1s': (r) => r.timings.duration < 1000,
  });
  

  sleep(1);
  

  const postId = Math.floor(Math.random() * 100) + 1; // Случайный ID от 1 до 100
  const singlePostResponse = http.get(`${BASE_URL}/posts/${postId}`);
  
  check(singlePostResponse, {
    'GET /posts/{id} status is 200': (r) => r.status === 200,
    'GET /posts/{id} has correct structure': (r) => {
      try {
        const body = JSON.parse(r.body);
        return body.hasOwnProperty('id') && 
               body.hasOwnProperty('title') && 
               body.hasOwnProperty('body');
      } catch {
        return false;
      }
    },
  });
  

  const testData = JSON.stringify({
    title: `Test post from virtual user ${__VU}`,
    body: 'This is a test post created during load testing',
    userId: 1,
  });
  
  const params = {
    headers: {
      'Content-Type': 'application/json',
    },
  };
  
  const createResponse = http.post(`${BASE_URL}/posts`, testData, params);
  
  check(createResponse, {
    'POST /posts status is 201': (r) => r.status === 201,
    'POST /posts created successfully': (r) => {
      try {
        const body = JSON.parse(r.body);
        return body.hasOwnProperty('id') && body.id > 100;
      } catch {
        return false;
      }
    },
  });
  

  sleep(Math.random() * 2);
}
export function setup() {
  console.log('Начинаем нагрузочное тестирование API...');
  console.log(`Цель: проверить устойчивость ${options.stages[1].target} VU`);
  return { startTime: new Date().toISOString() };
}


export function teardown(data) {
  console.log('Нагрузочное тестирование завершено');
  console.log(` Начато: ${data.startTime}`);
  console.log(` Завершено: ${new Date().toISOString()}`);
}