// Entry point on Cloudflare: the worker plus one small counter, which lives in a single place so that no use is missed.
import {DurableObject} from "cloudflare:workers";
import worker, {counter} from "./worker.js";

export class Meter extends DurableObject {
  constructor(state, env) { super(state, env); this.count = counter(state.storage.sql) }
  take(address, limits) { return this.count.take(address, limits) }
  back(who) { return this.count.back(who) }
}
export default worker;
