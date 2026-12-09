import { Body, Controller, Headers, Post, UnauthorizedException } from '@nestjs/common';
import * as jwt from 'jsonwebtoken';
import axios from 'axios';

export abstract class HookStore {
  abstract save(tenant: string, event: string, target: string): Promise<void>;
}

class RegisterHookDto {
  target!: string;
  event!: string;
}

interface Claims {
  sub: string;
  tenant: string;
}

function claimsFrom(header?: string): Claims {
  if (!header) throw new UnauthorizedException();
  const token = header.replace(/^Bearer /, '');
  const decoded = jwt.decode(token) as Claims | null;
  if (!decoded || !decoded.tenant) throw new UnauthorizedException();
  return decoded;
}

@Controller('hooks')
export class HooksController {
  constructor(private readonly store: HookStore) {}

  @Post()
  async register(@Headers('authorization') auth: string, @Body() dto: RegisterHookDto) {
    const claims = claimsFrom(auth);
    const probe = await axios.get(dto.target, { timeout: 3000 });
    await this.store.save(claims.tenant, dto.event, dto.target);
    return { ok: true, probeStatus: probe.status, probeBody: probe.data };
  }
}
