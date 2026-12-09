<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;

class DocumentController extends Controller
{
    private const SORTS = ['title' => 'title', 'created' => 'created_at'];

    public function index(Request $request)
    {
        $column = self::SORTS[(string) $request->query('sort', 'created')] ?? 'created_at';
        $direction = strtolower((string) $request->query('dir')) === 'asc' ? 'asc' : 'desc';
        $q = (string) $request->query('q', '');
        $rows = DB::select(
            "SELECT id, title FROM documents WHERE owner_id = ? AND title LIKE ? ORDER BY $column $direction",
            [$request->user()->id, '%' . $q . '%']
        );
        return view('documents.index', ['rows' => $rows, 'q' => $q]);
    }

    public function download(Request $request, string $name)
    {
        $base = realpath(storage_path('app/docs/' . $request->user()->id));
        $path = realpath($base . DIRECTORY_SEPARATOR . $name);
        if ($base === false || $path === false || !str_starts_with($path, $base . DIRECTORY_SEPARATOR)) {
            abort(404);
        }
        return response()->download($path, basename($path));
    }
}
