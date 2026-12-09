<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Hash;

class AccountController extends Controller
{
    public function __construct()
    {
        $this->middleware('auth');
    }

    public function update(Request $request)
    {
        $request->validate([
            'name' => 'sometimes|string|max:120',
            'email' => 'sometimes|email|unique:users,email,' . $request->user()->id,
        ]);
        $user = $request->user();
        $user->forceFill($request->except(['password', '_token']))->save();
        return response()->json($user->only(['id', 'name', 'email']));
    }

    public function changePassword(Request $request)
    {
        $request->validate(['current' => 'required', 'password' => 'required|min:12|confirmed']);
        $user = $request->user();
        if (!Hash::check($request->input('current'), $user->password)) {
            return response()->json(['error' => 'invalid credentials'], 422);
        }
        $user->password = Hash::make($request->input('password'));
        $user->save();
        return response()->json(['ok' => true]);
    }
}
