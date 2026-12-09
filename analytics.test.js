import test from 'node:test';import assert from 'node:assert/strict';import {sample,aggregate,csv} from './analytics.js';
test('known totals and margin',()=>{const a=aggregate([{month:'2026-01',region:'A',category:'B',units:3,price:10,cost:4}]);assert.equal(a.revenue,30);assert.equal(a.profit,18);assert.equal(a.margin,60)});
test('filters and empty results',()=>{assert.equal(aggregate(sample,{region:'missing'}).margin,0);assert.ok(aggregate(sample,{region:'Centro'}).selected.every(r=>r.region==='Centro'))});
test('CSV follows filtered selection',()=>{const a=aggregate(sample,{region:'Norte'});assert.equal(csv(a.selected).trim().split('\n').length,a.selected.length+1)});
