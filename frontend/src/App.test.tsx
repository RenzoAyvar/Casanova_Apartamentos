import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react';
import App from './App';

describe('CasaNova catalog',()=>{
  afterEach(()=>{cleanup();vi.unstubAllGlobals()});
  beforeEach(()=>{
    vi.stubGlobal('fetch',vi.fn(async(url:string)=>{
      if(url.endsWith('/buildings'))return new Response(JSON.stringify([{id:1,name:'Torre Demo',address:'Av. Central',latitude:-12,longitude:-77}]),{status:200});
      if(url.endsWith('/apartments'))return new Response(JSON.stringify([{id:1,building_id:1,number:'101',floor:1,area:55,bedrooms:2,bathrooms:1,price:100000,description:'Unidad demo',state:'Disponible'}]),{status:200});
      return new Response('',{status:401});
    }));
  });
  it('renders public building and apartment information without login',async()=>{
    render(<App/>);
    expect(await screen.findByText('Torre Demo')).toBeTruthy();
    fireEvent.click(screen.getByText(/Ver departamentos/));
    await waitFor(()=>expect(screen.getByText('Departamento 101')).toBeTruthy());
    await waitFor(()=>expect(document.querySelectorAll('.leaflet-marker-icon').length).toBe(1));
    expect(document.querySelector('.leaflet-control-attribution')?.textContent).toContain('OpenStreetMap');
  });
  it('shows administrator sign-in without exposing management actions',async()=>{
    render(<App/>);
    expect(await screen.findByRole('button',{name:'Iniciar sesión'})).toBeTruthy();
    expect(screen.queryByText('Agregar edificio')).toBeNull();
  });
  it('recovers the session-bound CSRF token after reload before allowing writes',async()=>{
    const calls: Array<{url:string;init:RequestInit}> = [];
    vi.stubGlobal('fetch',vi.fn(async(input:string|URL,init:RequestInit={})=>{
      const url=String(input);calls.push({url,init});
      if(url.endsWith('/auth/session'))return new Response(JSON.stringify({authenticated:true,expires_in:900}),{status:200});
      if(url.endsWith('/auth/csrf'))return new Response(JSON.stringify({csrf_token:'csrf-from-session'}),{status:200});
      if(url.endsWith('/buildings')&&init.method==='POST')return new Response(JSON.stringify({id:2,name:'Edificio nuevo',address:'Calle nueva',latitude:0,longitude:0}),{status:201});
      if(url.endsWith('/buildings'))return new Response(JSON.stringify([]),{status:200});
      if(url.endsWith('/apartments'))return new Response(JSON.stringify([]),{status:200});
      return new Response(JSON.stringify({detail:'unauthorized'}),{status:401});
    }));
    render(<App/>);
    const name=await screen.findByLabelText('Nombre');
    fireEvent.change(name,{target:{value:'Edificio nuevo'}});
    fireEvent.change(screen.getByLabelText('Dirección'),{target:{value:'Calle nueva'}});
    fireEvent.change(screen.getByLabelText('Latitud'),{target:{value:'0'}});
    fireEvent.change(screen.getByLabelText('Longitud'),{target:{value:'0'}});
    fireEvent.click(screen.getByRole('button',{name:'Guardar edificio'}));
    await waitFor(()=>expect(calls.some(call=>call.url.endsWith('/buildings')&&call.init.method==='POST')).toBe(true));
    const write=calls.find(call=>call.url.endsWith('/buildings')&&call.init.method==='POST')!;
    expect((write.init.headers as Record<string,string>)['X-CSRF-Token']).toBe('csrf-from-session');
  });
});
